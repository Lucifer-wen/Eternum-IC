"""
Eternum-IC  ·  tools/release_key.py   (run via ReleaseKey.bat)

Every release is signed. The in-game updater installs an update only if
version.json carries a valid signature of one of the keys listed in
RELEASE_KEYS in core/updater.rpy - so nobody can push an update to players
just because they can create a release on GitHub (collaborators, a stolen
GitHub login). A key change can't sneak in either: players' updaters check
an update against the keys of the version they HAVE.

Each person who may release has their own key:

    ReleaseKey.bat setup     creates your key (asks for a password twice) and
                             adds your public key to core/updater.rpy -
                             commit that; it counts for players from the next
                             release on (made by someone already trusted)
    ReleaseKey.bat status    shows your key and whether it is unlocked
    ReleaseKey.bat forget    locks it again right now
    ReleaseKey.bat public    prints your public key line (to send to the owner
                             if you can't commit it yourself)

The password is asked once; after that the key stays unlocked for this
Windows user for 30 days - every release restarts the 30 days, so it only
locks after a month without a release.

Files (outside the repository, never commit them):
    %APPDATA%\\Eternum-IC\\release_key.json      your private key, encrypted
                                               with the password (scrypt +
                                               HMAC-SHA256). BACK IT UP, and
                                               don't lose the password: without
                                               them you can't sign anymore.
    %LOCALAPPDATA%\\Eternum-IC\\release_session.bin
                                               the unlocked key, protected by
                                               Windows for this user (DPAPI),
                                               with the time of its last use
ICMOD_RELEASE_KEY overrides the path of release_key.json.
"""

import base64
import getpass
import hashlib
import hmac
import io
import json
import os
import re
import sys
import time

import ecdsa

MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPDATER = os.path.join(MOD, "core", "updater.rpy")
SESSION_DAYS = 30
MIN_PASSWORD = 10


class KeyError_(Exception):
    pass


def _appdir(var, fallback):
    base = os.environ.get(var) or os.path.expanduser(fallback)
    d = os.path.join(base, "Eternum-IC")
    os.makedirs(d, exist_ok=True)
    return d


def key_path():
    return os.environ.get("ICMOD_RELEASE_KEY") or os.path.join(_appdir("APPDATA", "~"), "release_key.json")


def session_path():
    return os.path.join(_appdir("LOCALAPPDATA", "~"), "release_session.bin")


def b64(b):
    return base64.b64encode(b).decode("ascii")


def unb64(s):
    return base64.b64decode(s.encode("ascii"))


# ------------------------------------------------------------------ signing

def public_of(seed):
    return ecdsa.SigningKey.from_string(seed, curve=ecdsa.Ed25519).get_verifying_key().to_string()


def signed_bytes(info):
    """What a signature covers: version.json without its signature fields."""
    data = dict((k, v) for k, v in info.items() if k not in ("sig", "signer"))
    return json.dumps(data, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sign_info(info, name, seed):
    sk = ecdsa.SigningKey.from_string(seed, curve=ecdsa.Ed25519)
    info = dict(info)
    info["signer"] = name
    info["sig"] = b64(sk.sign(signed_bytes(info)))
    return info


def verify_info(info, keys):
    """Name of the key that signed `info` (keys: name -> base64), else None."""
    sig = info.get("sig")
    if not isinstance(sig, str):
        return None
    data = signed_bytes(info)
    for name, pub in keys.items():
        try:
            vk = ecdsa.VerifyingKey.from_string(unb64(pub), curve=ecdsa.Ed25519)
            if vk.verify(unb64(sig), data):
                return name
        except Exception:
            continue
    return None


# --------------------------------------------------- key file (password)

def _derive(password, salt):
    k = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2 ** 15, r=8, p=1,
                       maxmem=64 * 1024 * 1024, dklen=64)
    return k[:32], k[32:]


def _stream(key, nonce, n):
    out = b""
    i = 0
    while len(out) < n:
        out += hashlib.sha256(key + nonce + i.to_bytes(4, "big")).digest()
        i += 1
    return out[:n]


def encrypt_seed(seed, password):
    salt, nonce = os.urandom(16), os.urandom(16)
    ek, mk = _derive(password, salt)
    ct = bytes(a ^ b for a, b in zip(seed, _stream(ek, nonce, len(seed))))
    mac = hmac.new(mk, salt + nonce + ct, hashlib.sha256).digest()
    return {"salt": b64(salt), "nonce": b64(nonce), "ct": b64(ct), "mac": b64(mac)}


def decrypt_seed(box, password):
    salt, nonce, ct = unb64(box["salt"]), unb64(box["nonce"]), unb64(box["ct"])
    ek, mk = _derive(password, salt)
    mac = hmac.new(mk, salt + nonce + ct, hashlib.sha256).digest()
    if not hmac.compare_digest(mac, unb64(box["mac"])):
        raise KeyError_("wrong password")
    return bytes(a ^ b for a, b in zip(ct, _stream(ek, nonce, len(ct))))


def read_keyfile():
    p = key_path()
    if not os.path.exists(p):
        return None
    with io.open(p, encoding="utf-8") as f:
        return json.load(f)


# ------------------------------------------------- session (30 days, DPAPI)

def _dpapi(data, protect):
    if os.name != "nt":
        return data         # other systems: the file's permissions protect it
    import ctypes
    from ctypes import wintypes

    class BLOB(ctypes.Structure):
        _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]

    buf = ctypes.create_string_buffer(data, len(data))
    blob_in = BLOB(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))
    blob_out = BLOB()
    fn = ctypes.windll.crypt32.CryptProtectData if protect else ctypes.windll.crypt32.CryptUnprotectData
    if not fn(ctypes.byref(blob_in), None, None, None, None, 0, ctypes.byref(blob_out)):
        raise KeyError_("Windows could not %s the session" % ("protect" if protect else "read"))
    try:
        return ctypes.string_at(blob_out.pbData, blob_out.cbData)
    finally:
        ctypes.windll.kernel32.LocalFree(blob_out.pbData)


def _write_session(name, seed):
    raw = json.dumps({"name": name, "seed": b64(seed), "last": time.time()}).encode("utf-8")
    p = session_path()
    with open(p, "wb") as f:
        f.write(_dpapi(raw, True))
    try:
        os.chmod(p, 0o600)
    except OSError:
        pass


def _read_session():
    p = session_path()
    if not os.path.exists(p):
        return None
    try:
        with open(p, "rb") as f:
            s = json.loads(_dpapi(f.read(), False).decode("utf-8"))
    except Exception:
        forget()
        return None
    if time.time() - s["last"] > SESSION_DAYS * 86400:
        forget()
        return None
    return s


def forget():
    p = session_path()
    if os.path.exists(p):
        os.remove(p)


def unlock():
    """(name, seed) of your key; asks for the password only if it is locked."""
    kf = read_keyfile()
    if kf is None:
        raise KeyError_("you have no release key yet - run ReleaseKey.bat setup first")
    s = _read_session()
    if s is not None and s["name"] == kf["name"] and b64(public_of(unb64(s["seed"]))) == kf["public"]:
        seed = unb64(s["seed"])
    else:
        print("Release key of %s is locked." % kf["name"])
        for _attempt in range(3):
            try:
                seed = decrypt_seed(kf["box"], getpass.getpass("Password: "))
                break
            except KeyError_ as e:
                print("  %s" % e)
        else:
            raise KeyError_("wrong password")
        if b64(public_of(seed)) != kf["public"]:
            raise KeyError_("the key file is damaged")
        print("Unlocked for %d days (each release restarts them)." % SESSION_DAYS)
    _write_session(kf["name"], seed)       # restarts the 30 days
    return kf["name"], seed


def touch(name, seed):
    _write_session(name, seed)


# ------------------------------------------------------ core/updater.rpy

KEYS_RE = re.compile(r"(?ms)^(    RELEASE_KEYS = _bi\.dict\(\(\n)(.*?)(^    \)\)\n)")
KEY_LINE_RE = re.compile(r'^\s*\("([^"]+)",\s*"([A-Za-z0-9+/=]+)"\),\s*$')


def trusted_keys(text=None):
    """name -> public key, as listed in core/updater.rpy (or `text`)."""
    if text is None:
        with io.open(UPDATER, encoding="utf-8") as f:
            text = f.read()
    m = KEYS_RE.search(text)
    if not m:
        raise KeyError_("RELEASE_KEYS not found in core/updater.rpy")
    rv = {}
    for line in m.group(2).splitlines():
        km = KEY_LINE_RE.match(line)
        if km:
            rv[km.group(1)] = km.group(2)
    return rv


def key_line(name, public):
    return '        ("%s", "%s"),\n' % (name, public)


def add_trusted(name, public):
    with io.open(UPDATER, encoding="utf-8", newline="") as f:
        text = f.read()
    m = KEYS_RE.search(text)
    if not m:
        raise KeyError_("RELEASE_KEYS not found in core/updater.rpy")
    body = "".join(l for l in m.group(2).splitlines(True)
                   if not (KEY_LINE_RE.match(l) and KEY_LINE_RE.match(l).group(1) == name))
    body += key_line(name, public)
    text = text[:m.start(2)] + body + text[m.end(2):]
    with io.open(UPDATER, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ----------------------------------------------------------------- commands

def _git_user():
    import subprocess
    try:
        r = subprocess.run(["git", "config", "user.name"], cwd=MOD, capture_output=True, text=True)
        return r.stdout.strip()
    except Exception:
        return ""


def setup():
    if read_keyfile() is not None:
        kf = read_keyfile()
        print("You already have a release key (%s) in %s." % (kf["name"], key_path()))
        print("Delete that file first if you really want a new one - players' updaters")
        print("only accept the keys of the version they have.")
        return 1
    default = re.sub(r"[^\w.-]", "_", _git_user()) or "me"
    name = input("Your name for the key (e.g. your GitHub name) [%s]: " % default).strip() or default
    if not re.match(r"^[\w.-]+$", name):
        raise KeyError_("use letters, digits, . _ - only")
    print("\nChoose a password (at least %d characters). It protects the key file;" % MIN_PASSWORD)
    print("you type it once a month at most. If you lose it, you can't sign anymore.")
    while True:
        pw = getpass.getpass("Password: ")
        if len(pw) < MIN_PASSWORD:
            print("  too short")
            continue
        if getpass.getpass("Again: ") != pw:
            print("  not the same")
            continue
        break
    seed = os.urandom(32)
    public = b64(public_of(seed))
    with io.open(key_path(), "w", encoding="utf-8") as f:
        json.dump({"name": name, "public": public, "box": encrypt_seed(seed, pw),
                   "created": time.strftime("%Y-%m-%d")}, f, indent=1)
    _write_session(name, seed)
    add_trusted(name, public)
    print("\nKey created:   %s" % key_path())
    print("BACK THIS FILE UP (it's encrypted - a cloud drive or USB stick is fine).")
    print("\nYour public key was added to core/updater.rpy (RELEASE_KEYS).")
    print("Commit and push it. Players accept your releases once a release that")
    print("contains it is out - that release must be signed by a key they already")
    print("trust (or be the very first signed release).")
    return 0


def status():
    kf = read_keyfile()
    if kf is None:
        print("No release key. Run: ReleaseKey.bat setup")
        return 1
    print("Key:     %s  (%s)" % (kf["name"], key_path()))
    s = _read_session()
    if s is None:
        print("Status:  locked - the next release asks for the password")
    else:
        left = SESSION_DAYS - (time.time() - s["last"]) / 86400.0
        print("Status:  unlocked, locks in %.0f days without a release" % left)
    keys = trusted_keys()
    print("Trusted in core/updater.rpy: %s" % (", ".join(sorted(keys)) or "none"))
    if keys.get(kf["name"]) != kf["public"]:
        print("  -> YOUR key is not in that list (yet): ReleaseKey.bat public")
    return 0


def public():
    kf = read_keyfile()
    if kf is None:
        print("No release key. Run: ReleaseKey.bat setup")
        return 1
    print("Line for RELEASE_KEYS in core/updater.rpy:\n")
    print(key_line(kf["name"], kf["public"]).rstrip())
    return 0


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "status"
    try:
        if cmd == "setup":
            return setup()
        if cmd == "forget":
            forget()
            print("Locked. The next release asks for the password.")
            return 0
        if cmd == "public":
            return public()
        if cmd == "status":
            return status()
        print("usage: ReleaseKey.bat [setup | status | forget | public]")
        return 1
    except KeyError_ as e:
        print("ERROR: %s" % e)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

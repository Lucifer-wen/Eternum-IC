# How to make a release (and your release key)

No programming needed. Everything is done by **double-clicking** files in
the `Eternum-IC` folder and answering questions in the black window.

## Why a "release key"?

When a new version is released, players' games download and install it by
themselves. So only the right people may release. Every release is signed
with a personal key - like a signature that can't be faked. A player's game
only installs versions signed by someone on the list of trusted people.

You get your own key once. It is protected by a password you choose.

---

## 1. Get your key (only once)

1. Double-click **`ReleaseKey.bat`**.
2. Type **`1`** (*Set up my key*) and press Enter.
3. **Name:** type your GitHub name and press Enter. It will be public.
4. **Password:** choose one with at least 10 characters, type it, press
   Enter, then type it again. (You don't see what you type - that's normal.)
5. **Recovery code:** answer `Y`. A long code like `ZBVS-I2ER-DIU6-...`
   appears and is saved as a text file on your desktop.
   * **Print it** (or copy it to a USB stick you keep in a drawer).
   * Then **delete the text file** from the desktop.
   * Whoever has this code can sign releases - keep it like a spare house key.
6. At the end a line like `("YourName", "RjQvUA+QG...="),` is shown and
   already copied for you. It is **not secret**.
   * If you work with git: commit and push `core/updater.rpy`.
   * If not: paste the line into a message to the mod's owner (Lucifer-wen).
     They add it for you.

Your key counts once the next release that contains your line is out.

### Back up your key file

Your key is stored in this file:

    %APPDATA%\Eternum-IC\release_key.json

(Paste that into the address bar of the Windows Explorer.) Copy the file to a
cloud drive or a USB stick. It is locked with your password, so a copy in the
cloud is safe.

---

## 2. Make a release

1. All changes must be committed and pushed (ask a coder if you're unsure).
2. Double-click **`UploadNewRelease.bat`**.
3. It asks for your **GitHub account**: type your GitHub user name the first
   time. It is remembered, so next time just press Enter. If a browser window
   opens, sign in to GitHub with that account.
4. It asks **what kind of release** this is. Type the number and press
   Enter. It shows the new version number for each choice:

   | Type | Kind | When | Example |
   |---|---|---|---|
   | `1` | Major release | Big changes, a new main version | 2.0.4 -> **3.0.0** |
   | `2` | Minor release | New features or content | 2.0.4 -> **2.1.0** |
   | `3` | Hotfix | Only bug fixes (also just Enter) | 2.0.4 -> **2.0.5** |

5. If it asks for your password: type it. It is asked **at most once a
   month** - after that your key stays unlocked on this computer for 30 days
   after your last release.
6. Check what it shows (version, kind, your GitHub name), type `y`, press Enter.

Done - players get the update the next time they start the game.

---

## 3. Other things in `ReleaseKey.bat`

| Type | What it does |
|---|---|
| `2` Show status | Your name, whether your key is unlocked, whether you have a recovery code |
| `3` Copy my public key line | The line for the owner (see step 1.6), copied for you |
| `4` Create a recovery code | If you skipped it in step 1, or lost the paper - a new code replaces the old one |
| `5` I lost my key file or password | See below |
| `6` Lock my key now | E.g. on a computer you don't own - the next release asks for the password again |

---

## 4. I lost my key file or forgot my password

You need your **recovery code** (the printed one).

1. Get the newest version of the mod (`git pull`, or ask a coder).
2. Double-click **`ReleaseKey.bat`**, type **`5`**, press Enter.
3. Type your recovery code. Small letters, spaces or missing dashes don't
   matter; a typo is noticed.
4. Choose a **new** password (twice).
5. Commit and push `core/updater.rpy` - or send the shown line to the owner.
6. Make the next release as usual (part 2). That one release is signed with
   your recovery code, so players accept your new key. After that everything
   is normal again.

Then create a new recovery code (type `4`) and print it - the old paper still
works, but keep only one.

### No recovery code either?

* If **someone else** on the trusted list can still release: send them your
  new key line (`1` for a new key, then `3`) - their next release brings it to
  the players.
* If **nobody** can sign anymore: players' games won't install new versions by
  themselves. They have to download the new version from GitHub once by hand
  (unpack it into `game/` and replace the old files). After that, updates work
  again. Avoid this: keep your recovery code safe.

---

## 5. For the owner: who may release

The list of trusted people is `RELEASE_KEYS` near the top of
`core/updater.rpy` - one line per person, plus `-recovery` lines for their
recovery codes.

* **Add someone:** paste the line they sent you, commit, push, release.
* **Remove someone:** delete their two lines (`name` and `name-recovery`),
  commit, push, release. From that release on, players no longer accept
  versions signed by them.

A new person's key only counts after a release signed by someone already on
the list - so nobody can add themselves just by changing the file.

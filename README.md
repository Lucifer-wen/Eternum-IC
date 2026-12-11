# Eternum-IC

A mod for Eternum 0.9.5 (Ren'Py 8.3) that changes how the MC is related to
Nancy, Penelope, Dalia and Annie. The player picks a mode when a new game
starts; it can be changed any time under **Preferences → IC-MOD**.

| Mode | Map groups | Nancy→Mom in MC lines | Family last name |
|---|---|---|---|
| Full Incest | `mom` + `sister_full` | yes | Annie, Nancy, Dalia, Penelope |
| Nancy as Mom | `mom` | yes | Nancy, Dalia, Penelope |
| Annie as Sister | `sister` | – | Annie |
| Mom + Half-Sister | `mom` + `half_sister` | yes | – |
| Aunt + Stepsister | `aunt` | – | – |
| Disabled | – | – | – |

All of this is defined in one place: [core/modes.rpy](core/modes.rpy).

## Layout

```
core/        the engine
  bootstrap    `icmod` namespace, mod folder, logging
  modes        the mode table above
  syntax       the `icmod map` / `icmod labels` statements
  text         how lines are matched (quotes, dashes, tags, Multi-Mod points)
  patcher      applies a mode by rewriting the loaded script
  runtime      keeps the script in step with the saved mode, opt-in at start
  updater      opt-in updates from the GitHub releases
compat/      Multi-Mod / Bonus Mod detection, translation filter, old saves
ui/          opt-in menu, settings screen, update prompt, feedback / bug
             report window, last names, presplash
maps/        what each mode changes: maps/<group>/chNN.rpy + labels.rpy
labels/      whole scenes that replace a game label
assets/      pictures and fonts
tl/          translations of the mod (see tl/README.md)
dev/         developer tools, self-test, map check (not in the release zip)
tools/       release build/upload, release keys, converter for mod 1.x maps
server/      report-worker: receives the anonymous reports (not in the zip)
.github/     issue forms for feedback and bug reports
buildMod.bat, UploadNewRelease.bat, ReleaseKey.bat   see "Releasing"
HOW-TO-RELEASE.md   release guide for non-coders
```

## Updates

Off until the player switches on **Check online** in the IC-Mod settings
(Preferences → IC-MOD). Before that the mod makes no network request at all.

* **Ask me** – a new version is announced in the game: *Update now*, *Later*
  or *Skip this version*.
* **Auto update** – downloaded and installed in the background, then the game
  reloads and continues where it was.

The check is one small download (`version.json` of the latest release) at
game start; **Check now** asks again at any time. An update is only installed if the download's checksum and every
file in it match; files of the old version that the new one doesn't have are
removed, files that aren't part of a release (translations, your own files)
are never touched, and if anything fails, everything is restored.

Every release is signed: an update is only offered and installed if its
`version.json` carries a valid signature of one of the keys in
`RELEASE_KEYS` (core/updater.rpy) - see "Releasing".

A git checkout (a developer install) never updates itself. Instead the
settings page has an **Update test**: it runs the real installer on a copy in
`icmod_update_test/` next to the game folder (outside `game/`, so Ren'Py
doesn't load it) and writes `icmod_update_test.txt`:

* **Latest release** – your working copy -> the latest GitHub release.
* **Local build** – the latest release -> `dist/` from `buildMod.bat`; this
  is what players get once you upload it (it also checks that the version is
  newer, or the updater wouldn't offer it).

Both also force a failure at the last step on a second copy and check that
every file is restored. Not covered: the reload of the running game.

## Feedback and bug reports

Preferences → IC-MOD, top right: **Feedback** and **Report a bug**; Ren'Py's
error screen gets **Report this error**. A window in the game shows exactly
what is sent - the player's text, versions, mode, companion mods, language
and, for an error, the error message with folder names replaced by
`<game>` / `<home>`. Only **Send** sends it, anonymously, to the report
worker (`server/report-worker/`, a free Cloudflare Worker), which files it
as a GitHub issue labelled `anonymous` - players need no GitHub account.

`REPORT_URL` in ui/report.rpy is the worker's address; set it up once as
described in [server/report-worker/README.md](server/report-worker/README.md).
While it is empty, or with **Use GitHub instead**, the GitHub issue form
opens in the browser, pre-filled (`.github/ISSUE_TEMPLATE/`, account needed).

## How it works

Mod 1.x ran every line of dialogue through a filter while the game was
running. Mod 2 changes the loaded script instead, once per mode:

* dialogue lines, menu choices and phone chat messages get their new text,
* lines with a follow-up get a `call` into the follow-up block, which returns
  to the line after them,
* redirected labels continue in the replacement label.

Switching modes takes about a millisecond; the very first switch of a session
prepares everything once (about half a second). While playing, the mod costs
nothing. Nothing of this is saved — after loading, rollback or a return to the
main menu the mod re-applies the mode of the current game.

## Writing maps

Map files use their own statement; the full reference is at the top of
[core/syntax.rpy](core/syntax.rpy).

```renpy
icmod map mom:

    "Original line":
        "New line"

    "A line that occurs in several places":
        "Version A" after "The line right before it in the original"
        "Version B" at script5:1234 or script5:1290

    "Our friend disappeared.":
        "My brother disappeared." after "Our...":
            show train 6 with dis
            a "Follow-up lines are normal Ren'Py."

    "A line that stays as it is.":
        same after "The line before it":
            a "Injected after the original line."
```

* Write the original line exactly as in the game (copy it from the script).
* `after "..."` is preferred over `at file:line`: it works for the base game,
  Bonus Mod and Multi-Mod alike and survives updates that shift line numbers.
* MC lines in modes with Nancy as Mom get "Nancy" → "Mom" automatically; no
  entry needed. Exceptions are in `NANCY_KEEP` in core/text.rpy.
* New game version → new files `maps/<group>/ch10.rpy`.

Label redirects:

```renpy
icmod labels mom:
    potionslabel -> potionslabel_mod
```

## Developer tools

Only in a developer install (a git clone - `dev/` isn't in the release zip).
In the IC-Mod settings (Preferences → IC-MOD, top right):

* **Mark changed lines** – "IC-Mod" badge in the top right.
* **Show file:line** – e.g. `script5:1234`, ready for `at`.
* **Stop skip at changes** – skip (Ctrl/Tab) halts at every change.
* **Active rewrite** – F8 (or the "Rewrite" button) edits the line on screen.
  Enter saves it into the map files and shows the line again:
  * a line the chosen group already replaces → that replacement is edited
  * the group has an entry for the line, but none fits here → a variant is added
  * a new line → a new entry right after the entry of the last replaced line
    before it (or before the next one), so the file stays in script order
    while you play forward; otherwise at the end of `maps/<group>/chNN.rpy`
  * a line from the mod's own files (`labels/`, follow-ups) → edited in place

  * **Applies** – the condition: *Everywhere*, *After "previous line"* or
    *Only here* (`at script:line`). Preselected: none if the line exists only
    once, else the one that tells it apart. Works for existing replacements too.
  * **Inject after this line** – lines that play after the line, written as
    its follow-up block; unchanged text is written as `same`. Made for people
    who don't program: buttons add a line (speakers, narration, picture,
    pause, condition, scene), dialogue can be typed as `Nancy: Hello` (written
    as `n "Hello"`), and every problem is explained in plain words with an
    example (unknown speaker, missing quote or colon, wrong indentation,
    label or picture that doesn't exist, ...). The scripts reload afterwards
    and the game stays at the line.
  * Hovering any option explains it in the info line.
  * `[variables]` and `{tags}` are highlighted; hovering one explains it.
    Descriptions of the game's variables: `dev/textvars.rpy` (without one the
    current value is shown).
  * **Open file** opens the map file at the place it writes to.

  If a file was changed on disk meanwhile, nothing is written.
* **Jump to chapter** – 1 ... 9 (later chapters are found by themselves):
  in a running game it continues there at the chapter's start, from the main
  menu it starts a new game there. Music and sounds are stopped (volumes
  back to normal). Choices of skipped chapters keep their start values.
* **F10 reloads scripts** – when switched on, F10 reloads the scripts
  without restarting the game.

From a console in the game folder:

```
lib/py3-windows-x86_64/python.exe Eternum.py . icmodcheck
lib/py3-windows-x86_64/python.exe Eternum.py . icmodtest [old IncestMod.rpy]
```

* `icmodcheck` → `icmod_mapcheck.txt`: duplicate entries, original lines that
  don't exist in the game, variants whose `at`/`after` never fits, missing
  labels. Run it once per variant you support (base game, Bonus Mod, Multi-Mod).
* `icmodtest` → `icmod_selftest.txt`: applies every mode, checks the script
  wiring and timings. Given the old `IncestMod.rpy`, it also compares every
  line with what mod 1.x produced.

`icmod_log.txt` (next to `log.txt`) records startup, timings and problems.

## Releasing

### Release keys (once per person)

**Step-by-step guide for everyone, no coding needed: [HOW-TO-RELEASE.md](HOW-TO-RELEASE.md).**

Collaborators can create releases on GitHub - and so could anyone with a
stolen login. That alone must not reach players, so releases are signed and
the updater checks the signature against `RELEASE_KEYS` of the version the
player *has*.

* Double-click `ReleaseKey.bat` for a menu: set up your key (password, plus
  a recovery code to print), status, copy your public key line, new recovery
  code, "I lost my key", lock now. (Also as `ReleaseKey.bat setup | status |
  public | recovery | recover | forget`.)
* `setup` adds your public key to `RELEASE_KEYS` in core/updater.rpy (and
  `<name>-recovery` for the recovery code). Commit that - or send the line to
  someone who can. It counts for players once a release containing it is out,
  signed by someone already trusted (the very first signed release: anyone).
  Removing the lines withdraws a key with the next release.
* The password is asked once; the key then stays unlocked for this Windows
  user (DPAPI) and locks after **30 days without a release**.
* Key file: `%APPDATA%\Eternum-IC\release_key.json`, encrypted with the
  password - back it up. Lost it or the password: "I lost my key" with the
  recovery code makes a new key, and the next release is signed with the
  recovery code once, so players accept the new key. Without key and
  recovery code (and no one else trusted), players' updaters accept no new
  release - they'd have to update by hand once.

### Making a release

The version number is handled for you. Both tools ask for the kind of
release and set `VERSION` in `core/bootstrap.rpy` to that step after the
latest release on GitHub (asked live, plus the tags `v<version>`):

| Choice | Kind | `2.0.4` becomes |
|---|---|---|
| `1` | Major release | `3.0.0` |
| `2` | Minor release | `2.1.0` |
| `3` | Hotfix (also Enter) | `2.0.5` |

`UploadNewRelease.bat` asks GitHub again right before uploading and stops
if someone released in the meantime.

1. Commit and push your changes.
2. `buildMod.bat` (optional) – sets the version, builds
   `dist/Eternum-IC-<version>.zip` (with a `manifest.json`) and
   `dist/version.json`, to test the zip locally. The changed `VERSION` line
   needn't be committed - `UploadNewRelease.bat` does that.
3. `UploadNewRelease.bat` – unlocks your release key (password at most once
   a month), sets the version, builds again, signs `version.json`, shows the
   GitHub account and asks. On "y" it commits and pushes the new version
   ("Set version to <x>") if needed, then publishes tag `v<version>` with the
   zip and `version.json` as the latest GitHub release; this is what the
   in-game updater looks at. It refuses uncommitted (other than the version
   line) or unpushed work. Login: it asks which GitHub account to release
   as (remembered, Enter keeps it; or `GITHUB_USER`) and takes that
   account's login from the Git Credential Manager (a browser sign-in opens
   if needed), or `GITHUB_TOKEN`. The version commit is pushed as that
   account too.

Both use the game's own Python (`lib/py3-windows-x86_64`), so the mod must sit
in an Eternum `game/` folder. Packed are the files git knows in `core/`,
`compat/`, `ui/`, `maps/`, `labels/`, `assets/`, the `tl/*.rpy` scripts and
this README - no `dev/`, `tools/`, `.rpyc` or language folders.

## Coming from mod 1.x

* Old saves: the mode is taken over when it is unambiguous; otherwise the
  player is told and asked to choose. Saves made *inside* a replaced scene of
  mod 1.x may not load, because those scenes moved to new files.
* Old maps: `tools/convert_legacy_maps.py` (already done for 0.9.5). It never
  guesses: anything it can't carry over 1:1 stays in the file as a commented
  original marked `NOT CONVERTED`.

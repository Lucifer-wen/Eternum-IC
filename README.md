# Eternum-IC

A mod for Eternum 0.9.5 (Ren'Py 8.3) that changes how the MC is related to
Nancy, Penelope, Dalia and Annie. The player picks a mode when a new game
starts; it can be changed any time under **Preferences → IC-Mod**.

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
compat/      Multi-Mod / Bonus Mod detection, translation filter
ui/          opt-in menu, settings screen, update prompt, last names, presplash
maps/        what each mode changes: maps/<group>/chNN.rpy + labels.rpy
labels/      whole scenes that replace a game label
assets/      pictures and fonts
tl/          translations of the mod (see tl/README.md)
dev/         developer tools, self-test, map check (not in the release zip)
tools/       release build/upload, converter for the maps of mod 1.x
buildMod.bat, UploadNewRelease.bat   see "Releasing"
```

## Updates

Off until the player switches on **Check online** in the IC-Mod settings
(Preferences → IC-MOD). Before that the mod makes no network request at all.

* **Ask me** – a new version is announced in the game: *Update now*, *Later*
  or *Skip this version*.
* **Auto update** – downloaded and installed in the background, then the game
  reloads and continues where it was.

The check is one small download (`version.json` of the latest release) at
game start. An update is only installed if the download's checksum and every
file in it match; files of the old version that the new one doesn't have are
removed, files that aren't part of a release (translations, your own files)
are never touched, and if anything fails, everything is restored.

A git checkout (a developer install) never updates itself.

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

  New entries only get `after "..."` / `at script:line` when the line exists
  more than once. If a file was changed on disk meanwhile, nothing is written.
* **F10 reloads the scripts.**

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

The version number is handled for you: if `VERSION` in `core/bootstrap.rpy`
isn't newer than the latest release (tag `v<version>`), both tools raise it to
the next patch version (`2.0.0` -> `2.0.1`). For a bigger step write it there
by hand (e.g. `2.1.0`) - a version that is already newer is kept.

1. Commit and push your changes.
2. `buildMod.bat` – sets the version, builds `dist/Eternum-IC-<version>.zip`
   (with a `manifest.json`) and `dist/version.json`, to test the zip locally.
3. `UploadNewRelease.bat` – sets the version, builds again, shows the GitHub
   account and asks. On "y" it commits and pushes the new version
   ("Set version to <x>") if needed, then publishes tag `v<version>` with the
   zip and `version.json` as the latest GitHub release; this is what the
   in-game updater looks at. It refuses uncommitted (other than the version
   line) or unpushed work. Login: the one git uses for github.com, or
   `GITHUB_TOKEN`.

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

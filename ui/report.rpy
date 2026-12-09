################################################################################
# Eternum-IC  ·  ui/report.rpy
#
# Feedback and bug reports, from:
#   IC-MOD settings   "Feedback" and "Report a bug" (top right)
#   Ren'Py's error screen ("An exception has occurred") -> "Report this error"
#
# Anonymous (REPORT_URL set): a window in the game shows exactly what will be
# sent - the player's text, versions/mode/companion mods/language and, for an
# error, the error message with folder names replaced (<game>, <home>, they
# can contain the user name). Only "Send" sends it, to the report worker
# (server/report-worker/), which files it as a GitHub issue labelled
# `anonymous`. No GitHub account needed, nothing else is ever sent.
#
# Without REPORT_URL (or "Use GitHub instead"): the GitHub issue form opens
# in the browser, pre-filled (.github/ISSUE_TEMPLATE/; needs an account).
################################################################################

init -900 python in icmod:
    import threading as _rp_threading

    # Address of the report worker, ".../report" (server/report-worker/README.md).
    # Empty: reports use the GitHub forms in the browser.
    REPORT_URL = "https://eternum-ic-report.lucifer-w.workers.dev/report"

    ISSUES_URL = "https://github.com/%s/issues/new" % UPDATE_REPO
    _MAX_URL_LOG = 5000     # characters of an error in a GitHub form URL
    _MAX_SEND_LOG = 18000   # characters of an error sent to the worker

    def report_info():
        """The environment block of a report (no personal data)."""
        lines = []
        def add(f):
            try:
                lines.append(f())
            except Exception:
                pass
        add(lambda: "Eternum-IC %s%s" % (VERSION, " (developer install)" if IS_DEV else ""))
        add(lambda: "Eternum %s, Ren'Py %s, %s" % (renpy.config.version, renpy.version_only, renpy.platform))
        add(lambda: "Mode: %s" % get_mode(effective_mode()).title)
        add(lambda: "Multi-Mod: %s, Bonus Mod: %s" % ("yes" if HAS_MULTIMOD else "no",
                                                      "yes" if HAS_BONUSMOD else "no"))
        add(lambda: "Language: %s" % (renpy.store._preferences.language or "English"))
        return "\n".join(lines)

    def _anonymise(text):
        """Folder names (which can contain the user name) -> placeholders."""
        import os
        for path, name in ((renpy.config.gamedir, "<game>"), (renpy.config.basedir, "<Eternum>"),
                           (os.path.expanduser("~"), "<home>")):
            if not path:
                continue
            for p in _bi.set((path, path.replace("\\", "/"), path.replace("/", "\\"))):
                text = text.replace(p, name)
        return text

    # ------------------------------------------------------------ the report

    class _Report(_bi.object):
        pass

    REP = _Report()
    REP.kind = None         # "feedback" / "bug" / "crash"; None: window closed
    REP.text = ""
    REP.info = ""
    REP.log = ""            # error message (crash), anonymised
    REP.full = ""           # whole traceback.txt, anonymised (clipboard)
    REP.in_mod = False
    REP.state = "edit"      # edit sending sent failed
    REP.message = ""
    REP.busy = False

    def _read_traceback(traceback_fn):
        import io
        try:
            with io.open(traceback_fn, encoding="utf-8-sig") as f:
                full = _anonymise(f.read())
        except Exception as e:
            full = "(traceback.txt could not be read: %s)" % (e,)
        short = full.split("-- Full Traceback", 1)[0].strip()
        return full, short

    def report_open(kind, traceback_fn=None):
        """The buttons: the in-game window (anonymous) or the GitHub form."""
        REP.kind = kind
        REP.text = ""
        REP.info = report_info()
        REP.log = REP.full = ""
        REP.in_mod = False
        if kind == "crash" and traceback_fn:
            REP.full, short = _read_traceback(traceback_fn)
            REP.log = short if _bi.len(short) <= _MAX_SEND_LOG else short[:_MAX_SEND_LOG] + "\n[...]"
            REP.in_mod = ROOT in REP.full or "Eternum-IC" in REP.full
        if not REPORT_URL:
            report_github()
            return
        REP.state = "edit"
        REP.message = ""
        renpy.show_screen("icmod_report")
        renpy.restart_interaction()

    def report_close():
        REP.kind = None
        renpy.hide_screen("icmod_report")
        renpy.restart_interaction()

    def _open_url(url):
        import webbrowser
        try:
            webbrowser.open(url)
            return True
        except Exception as e:
            log("could not open the browser: %r", e)
            return False

    def report_github():
        """The GitHub issue form in the browser, pre-filled (needs an account)."""
        try:
            from urllib.parse import urlencode
        except ImportError:
            from urllib import urlencode
        if REP.kind == "feedback":
            params = [("template", "feedback.yml"), ("feedback", REP.text), ("info", REP.info)]
        else:
            params = [("template", "bug_report.yml"), ("what", REP.text), ("info", REP.info)]
        if REP.kind == "crash":
            log_ = REP.log if _bi.len(REP.log) <= _MAX_URL_LOG else REP.log[:_MAX_URL_LOG] + "\n[...]"
            params.append(("log", "```\n%s\n```" % log_))
            if not REP.text:
                params[1] = ("what", "The game showed an error (%s)." % (
                    "the mod's files are part of it" if REP.in_mod else
                    "the mod's files are NOT part of it - maybe a problem of the game itself"))
            # The whole error, ready to paste, in case the form shows only a part.
            try:
                import pygame_sdl2.scrap
                text = ("```\n%s\n```\n" % REP.full).replace("\n", "\r\n")
                pygame_sdl2.scrap.put(pygame_sdl2.SCRAP_TEXT, text.encode("utf-8"))
            except Exception:
                pass
        params = [(k, v) for k, v in params if v]
        if _open_url(ISSUES_URL + "?" + urlencode(params)):
            try:
                renpy.notify("The form opens in your browser (GitHub).")
            except Exception:
                pass

    # ---------------------------------------------------------------- send

    def _send_worker(payload):
        try:
            import requests
            r = requests.post(REPORT_URL, json=payload, timeout=30,
                              headers={"User-Agent": "Eternum-IC/%s" % VERSION})
            try:
                data = r.json()
            except Exception:
                data = {}
            if r.status_code == 200 and data.get("ok"):
                REP.state = "sent"
                REP.message = "Sent - thank you! It is report #%s on GitHub." % data.get("number", "?")
            else:
                REP.state = "failed"
                REP.message = "Not sent: %s" % (data.get("error") or "the server answered %d" % r.status_code)
        except Exception as e:
            log("report not sent: %r", e)
            REP.state = "failed"
            REP.message = "Not sent - no connection to the report server (%s)." % e.__class__.__name__
        finally:
            REP.busy = False

    def report_send():
        if REP.busy:
            return
        if not REP.text.strip() and REP.kind != "crash":
            REP.state = "failed"
            REP.message = "Please write something first."
            renpy.restart_interaction()
            return
        payload = _bi.dict(kind=REP.kind, text=REP.text.strip(), info=REP.info, log=REP.log)
        REP.busy = True
        REP.state = "sending"
        REP.message = "Sending..."
        t = _rp_threading.Thread(target=_send_worker, args=(payload,), name="icmod-report")
        t.daemon = True
        t.start()
        renpy.restart_interaction()

    def report_poll():
        pass        # the timer's restart is all the screen needs

    class _ReportInput(renpy.store.InputValue):
        default = True
        editable = True
        returnable = False

        def get_text(self):
            return REP.text

        def set_text(self, s):
            REP.text = s
            renpy.restart_interaction()

        def enter(self):
            report_send()
            raise renpy.IgnoreEvent()

    def ReportInput():
        return _ReportInput()

    # Old names (settings page).
    def report_feedback():
        report_open("feedback")

    def report_bug():
        report_open("bug")

    def report_crash(traceback_fn):
        report_open("crash", traceback_fn)

style icmod_report_text is default:
    font gui.interface_text_font
    size 26
    color "#f1f1f1"

style icmod_report_small is icmod_report_text:
    size 21
    color "#8c8c8c"

style icmod_report_input is icmod_report_text:
    size 26
    color "#ffffff"

style icmod_report_button is default:
    padding (14, 6, 14, 6)
    background Solid("#ffffff10")
    hover_background Solid("#00cc9950")
    insensitive_background Solid("#ffffff06")
style icmod_report_button_text is default:
    font gui.interface_text_font
    size 28
    color "#f1f1f1"
    insensitive_color "#555555"

# The report window. Also shown over Ren'Py's error screen, so it sits on
# that layer, above it, and uses no game styles.
screen icmod_report():
    modal True
    layer config.interface_layer
    zorder 1100

    default value = icmod.ReportInput()
    $ rep = icmod.REP

    if icmod.REP.busy:
        timer 0.3 repeat True action Function(icmod.report_poll)

    key "game_menu" action Function(icmod.report_close)

    add Solid("#000000c0")

    frame:
        xalign 0.5
        yalign 0.4
        xsize 1300
        padding (40, 28, 40, 28)
        background Solid("#0a0a0af4")

        vbox:
            spacing 12

            text ({"feedback": _("Send feedback"), "bug": _("Report a bug"), "crash": _("Report this error")}.get(rep.kind, "")):
                style "icmod_report_text"
                size 44
                color "#00cc99"

            text ({"feedback": _("Ideas, wishes, praise, criticism - write anything:"),
                   "bug": _("What happened, and where? (Chapter or scene, what you did before.) For a wrong line, copy the line."),
                   "crash": _("What did you do right before the error? (Optional - the error itself is attached.)")}.get(rep.kind, "")):
                style "icmod_report_small"
                color "#c8c8c8"

            button:
                xfill True
                yminimum 160
                padding (16, 10, 16, 10)
                background Solid("#ffffff10")
                key_events True
                action value.Enable()
                input:
                    value value
                    style "icmod_report_input"
                    multiline True
                    copypaste True
                    xmaximum 1180

            text _("This is sent along:") style "icmod_report_small"
            text rep.info style "icmod_report_small" substitute False xpos 20
            if rep.log:
                text (_("the error message (folder names removed), %d lines:") % len(rep.log.splitlines())) style "icmod_report_small"
                viewport:
                    xpos 20
                    ymaximum 140
                    mousewheel True
                    scrollbars "vertical"
                    text rep.log style "icmod_report_small" size 17 substitute False

            text _("It is sent anonymously and becomes a public report on GitHub (github.com/Lucifer-wen/Eternum-IC/issues) - don't write personal data. Nothing else is sent."):
                style "icmod_report_small"

            if rep.message:
                text rep.message style "icmod_report_text" substitute False color ("#00cc99" if rep.state == "sent" else "#ff6060" if rep.state == "failed" else "#c8c8c8")

            hbox:
                xfill True
                textbutton _("Use GitHub instead"):
                    style "icmod_report_button"
                    action Function(icmod.report_github)
                hbox:
                    xalign 1.0
                    spacing 24
                    textbutton (_("Close") if rep.state == "sent" else _("Cancel")):
                        style "icmod_report_button"
                        action Function(icmod.report_close)
                    if rep.state != "sent":
                        textbutton _("Send"):
                            style "icmod_report_button"
                            action Function(icmod.report_send)
                            sensitive not rep.busy

# Ren'Py's own extension point for the error screen: its buttons (as in
# renpy/common/_errorhandling.rpym) plus ours.
screen _exception_actions(traceback_fn, tt, *args):

    textbutton _("Open"):
        action _EditFile(traceback_fn)
        hovered tt.action(_("Opens the traceback.txt file in a text editor."))

    textbutton _("Copy BBCode"):
        action _CopyFile(traceback_fn, u"[code]\n{}[/code]\n")
        hovered tt.action(_("Copies the traceback.txt file to the clipboard as BBcode for forums like https://lemmasoft.renai.us/."))

    textbutton _("Copy Markdown"):
        action _CopyFile(traceback_fn, u"```\n{}```\n")
        hovered tt.action(_("Copies the traceback.txt file to the clipboard as Markdown for Discord."))

    # Guarded: the error may have happened before the mod was set up.
    $ _icmod_crash = getattr(renpy.store.__dict__.get("icmod"), "report_crash", None)
    if _icmod_crash is not None:
        textbutton _("Report this error"):
            action Function(_icmod_crash, traceback_fn)
            hovered tt.action(_("Sends this error to the Eternum-IC authors - you see everything before it is sent (folder names are removed). No account needed."))

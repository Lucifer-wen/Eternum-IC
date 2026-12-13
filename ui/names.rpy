################################################################################
# Eternum-IC  ·  ui/names.rpy
#
# Family members carry the MC's last name: in the phone chat headers and on
# the character info screen (pax.rpy, `sc_sub_point`). Who counts as family
# comes from the mode table (core/modes.rpy, `family=`).
#
# The header/name pictures have the first name baked in; the last name is
# drawn on top at runtime, so it follows the player's chosen last name.
################################################################################

# After the game's own image and screen definitions, so ours win.
init offset = 50

style icmod_chat_name is default:
    font icmod.path("assets", "chat_thumbnails", "ARLRDBD.TTF")
    size 40
    color "#000000"
    outlines [(2, "#ffffffd0")]
    kerning 1
    textalign 1.0
    yalign 0.5

style icmod_info_last_name is default:
    font icmod.path("assets", "info_names", "Anton-Regular.ttf")
    # Fitted to the game's own last names (gui/sp2/*_l.png, e.g. HERNANDEZ):
    # Anton 49 with 2.5px between the letters.
    size 49
    color "#f1f1f1"
    kerning 2.5
    outlines []

style icmod_info_last_name_shadow is icmod_info_last_name:
    color "#000000"

style icmod_info_last_name_glow is icmod_info_last_name:
    color "#ffffff"

init python in icmod:
    from renpy.display.layout import Composite, DynamicDisplayable
    from renpy.display.transform import Transform
    from renpy.text.text import Text

    DEFAULT_LAST_NAMES = _bi.dict(annie="Winters", nancy="Carter", dalia="Carter", penelope="Carter")

    def mc_last_name():
        try:
            s = renpy.substitute("[lastname]")
            if s and s != "[lastname]":
                return s
        except Exception:
            pass
        for attr in ("lastname", "mc_lastname", "last_name", "surname"):
            v = _bi.getattr(renpy.store, attr, None)
            if _bi.isinstance(v, _bi.str) and v.strip():
                return v.strip()
        return "Richards"

    def last_name(char):
        """Last name `char` has in the current mode."""
        if char in get_mode(effective_mode()).family:
            return mc_last_name()
        return DEFAULT_LAST_NAMES.get(char, "")

    def _cached_dynamic(key_fn, build_fn):
        """DynamicDisplayable that only rebuilds when key_fn() changes."""
        cache = _bi.dict()
        def render(st, at):
            key = key_fn()
            if cache.get("key") != key or "d" not in cache:
                cache["key"] = key
                cache["d"] = build_fn(key, st, at)
            return cache["d"], None
        return DynamicDisplayable(render)

    # ---------------------------------------------------------- chat headers

    CHAT_THUMB_SIZE = (1225, 245)
    CHAT_TEXT_RIGHT = 980        # right edge of the name, left of the avatar

    def chat_thumbnail(char, picture, first):
        def key():
            last = last_name(char).strip()
            return "%s %s" % (first, last) if last else first

        def build(label, st, at):
            text = Text(label, style="icmod_chat_name")
            w, h = renpy.render(text, CHAT_THUMB_SIZE[0], CHAT_THUMB_SIZE[1], st, at).get_size()
            x = _bi.max(0, CHAT_TEXT_RIGHT - _bi.int(w))
            y = (CHAT_THUMB_SIZE[1] - _bi.int(h)) // 2
            return Composite(CHAT_THUMB_SIZE, (0, 0), path("assets", "chat_thumbnails", picture), (x, y), text)

        return _cached_dynamic(key, build)

    # ----------------------------------------------------------- info screen

    INFO_SIZE = (1920, 1080)
    INFO_TEXT_POS = (45, 194)

    # The game's look, measured on gui/sp2/dalia_l.png (CARTER): a wide black
    # shadow down-right and a thin white glow. Blurred layers get a margin,
    # so the blur isn't cut off at the text's edges.
    INFO_PAD = 60

    def _padded(last, style, w, h):
        p = INFO_PAD
        return Composite((w + 2 * p, h + 2 * p), (p, p), Text(last, style=style))

    def _info_layers(last, st, at):
        """(below, above): drawn under and over the name picture."""
        base = Text(last, style="icmod_info_last_name")
        w, h = renpy.render(base, INFO_SIZE[0], INFO_SIZE[1], st, at).get_size()
        w, h = _bi.int(w) + 1, _bi.int(h) + 1
        x, y = INFO_TEXT_POS
        p = INFO_PAD
        shadow = _padded(last, "icmod_info_last_name_shadow", w, h)
        glow = _padded(last, "icmod_info_last_name_glow", w, h)
        below = [
            # Two copies: one is too faint near the letters.
            (x + 6 - p, y + 9 - p), Transform(shadow, blur=18.0, alpha=0.8),
            (x + 6 - p, y + 9 - p), Transform(shadow, blur=18.0, alpha=0.8),
        ]
        above = [
            (x - p, y - p), Transform(glow, blur=3.0, alpha=0.9),
            (x, y), base,
        ]
        return below, above

    def info_name(char):
        def key():
            return last_name(char).strip().upper()

        def build(last, st, at):
            below, above = _info_layers(last, st, at) if last else ([], [])
            # Shadow under the picture, the name itself over it: first and
            # last name then lie side by side, as in the game's pictures.
            parts = below + [(0, 0), path("assets", "info_names", char + "_l.png")] + above
            return Composite(INFO_SIZE, *parts)

        return _cached_dynamic(key, build)

    INFO_NAMES = _bi.dict((c, info_name(c)) for c in FAMILY)

    def info_name_picture(char):
        """Replacement for "gui/sp2/<char>_l.png" on the info screen."""
        return INFO_NAMES.get(char) or "gui/sp2/%s_l.png" % char

image chat_annie_1 = icmod.chat_thumbnail("annie", "chat_annie_1_icmod.png", "Annie")
image chat_dalia_1 = icmod.chat_thumbnail("dalia", "chat_dalia_1_icmod.png", "Dalia")
image chat_dalia_1b = icmod.chat_thumbnail("dalia", "chat_dalia_1b_icmod.png", "Dalia")
image chat_nancy_1 = icmod.chat_thumbnail("nancy", "chat_nancy_1_icmod.png", "Nancy")
image chat_penelope_1 = icmod.chat_thumbnail("penelope", "chat_penelope_1.png", "Penelope")

# Copy of `sc_sub_point` from pax.rpy (Eternum 0.9.5). Only the two lines
# marked IC differ. Re-copy it if a game update changes the original.
screen sc_sub_point(hovered=None, selected=None, data=None):

    if selected:
        $ loc_points = getattr(store, selected + "_points")
        $ assets = { "nova": ["nova_bg.png", "nova_h.png", "nova_l.png", "nova_d.png"], "calypso": ["calypso_bg.png", "calypso_h.png", "calypso_l.png", "calypso_d.png"], "annie": ["annie_bg.png", "annie_h.png", "annie_l.png", "annie_d.png"], "dalia": ["dalia_bg.png", "dalia_h.png", "dalia_l.png", "dalia_d.png"], "alex": ["alex_bg.png", "alex_h.png", "alex_l.png", "alex_d.png"], "penelope": ["penelope_bg.png", "penelope_h.png", "penelope_l.png", "penelope_d.png"], "luna": ["luna_bg.png", "luna_h.png", "luna_l.png", "luna_d.png"], "nancy": ["nancy_bg.png", "nancy_h.png", "nancy_l.png", "nancy_d.png"], }
        add icmod.info_name_picture(selected)  # IC
        if data:
            add "gui/sp2/" + data
        else:
            add "gui/sp2/" + assets[selected][3]
        add "gui/sp2/relationship.png"
        hbox:
            pos (32, 350)
            spacing -36
            add "bios_heart_on"
            for i in range(2, 7):
                if getattr(girls_hearts[selected], f"hearts{i}") != -1 and loc_points >= getattr(girls_hearts[selected], f"hearts{i}"):
                    add "bios_heart_on"
                else:
                    add "bios_heart_off"
    else:
        $ loc_points = getattr(store, hovered + "_points")
        add "gui/sp2/" + str(hovered) + "_bg.png" at pp2_fade_in
        if hovered == "calypso":
            add 'gui/sp2/calypso_h.png' at pp2_fl
        else:
            add "lk_" + hovered + str(looks[hovered][current_look] if 0 <= current_look < len(looks[hovered]) else 0) xoffset 500 at pp2_fl
        add icmod.info_name_picture(str(hovered)) at fbottom(0.0)  # IC
        if data:
            add "gui/sp2/" + data at fbottom(0.1)
        else:
            add "gui/sp2/" + str(hovered) + "_d.png" at fbottom(0.1)
        add "gui/sp2/relationship.png" at fbottom(0.05)
        hbox:
            pos (32, 350)
            spacing -36
            add "bios_heart_on"
            for i in range(2, 7):
                if getattr(girls_hearts[hovered], f"hearts{i}") != -1 and loc_points >= getattr(girls_hearts[hovered], f"hearts{i}"):
                    add "bios_heart_on"
                else:
                    add "bios_heart_off"
            at hearts_h()

################################################################################
# Eternum-IC  ·  dev/textvars.rpy
#
# What the game's [variables] in dialogue mean - shown when hovering one in
# Active rewrite (dev/rewrite.rpy). Without an entry here the tooltip shows
# only the variable's current value.
#
# Add a line per variable: "name": "what it is (default value)".
# Flags like [mc!u] are explained by themselves (!u = upper case, ...);
# Multi-Mod point markers ([gr], [nancy_pts], ...) and Bonus Mod colours
# ([walk_points], ...) are known to the tool already.
################################################################################

init -899 python in icmod:

    VAR_DOCS.update({
        "mc": "The MC's first name, chosen by the player (default: Orion).",
        "lastname": "The family's last name, chosen by the player (default: Richards). "
                    "In modes with a shared family name Nancy, Dalia, Penelope / Annie carry it too.",
        "mc_dash": "Stuttered MC name, e.g. \"O-Orion\".",
        "mcshort": "First two letters of the MC's name, e.g. \"Or\".",
        "noflmc": "The MC's name without its first letter, e.g. \"rion\".",
        "namelong": "Last letter of the MC's name five times, e.g. \"nnnnn\" (a drawn-out call).",
        "nickname": "The MC's nickname in the Eternum world (Nobody, Heracles, Eros or typed by the player).",
        "mcpsex": "What the girl calls the MC in that scene (master, daddy or typed by the player; script9).",
        "money": "The MC's money.",
    })

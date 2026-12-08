################################################################################
# Eternum-IC map  ·  group `sister`  ·  ch09
# Annie as sister - used by "Annie as Sister" alone
# Format: see core/syntax.rpy
################################################################################

icmod map sister:

    # v0.9 script9.rpy

    # OS script9:432 (p)
    "*Grumbling to herself* I had a feeling something was going on between him and Nova. Or Annie. Or even Luna, for that matter!":
        "*Grumbling to herself* I had a feeling something was going on between him and Nova. Or Alex. Or even Luna, for that matter!"

    # OS script9:3008
    "Our...":
        "My..."

    # OS script9:3009
    "Our friend disappeared.":
        "My brother disappeared."

    # OS script9:3014
    "She mentioned he sometimes plays Eternum for hours on end, right? Or maybe he just went to visit some family for a few days!":
        "She mentioned he sometimes plays Eternum for hours on end, right? Or maybe he just went to visit your father again for a few days!"

    # OS script9:3016
    "His only family is a drunk skunk of a father living an ocean away.":
        "Our father is a drunk skunk of a man living an ocean away."

    # OS script9:3272
    "I can't live without him, Nova.":
        "I don't know how to live without him, Nova."

    # OS script9:9919
    # Original non-inject version
    #"Annie flew back to the UK a few days ago to spend Christmas with her family and all, but she’s gonna be back before New Year’s Eve.":
    #    "Annie flew back to the UK a few days ago. Our grandparents invited us over for Christmas for the first time since we were kids.{p}Annie accepted their invite, but I already saw them when I went back recently so I'm staying here. She’s gonna be back before New Year’s Eve.",

    # OS script9:9919 {inject}
    # Bonus Mod
    # Multi Mod
    "Annie flew back to the UK a few days ago to spend Christmas with her family and all, but she’s gonna be back before New Year’s Eve.":
        "Annie flew back to the UK a few days ago to spend Christmas with our grandparents. They haven’t been able to invite us over for the holidays since we were kids, so Annie took them up on the offer." at script9:9919 or script9:9983 or script9:9927:
            mc "I already saw them when I went back to the UK, so I’m staying here this time. Annie’s gonna be back before New Year’s Eve."

    # OS script9:9941
    "Nova's doing the family thing too.":
        "Nova's got family visiting."

    # OS script9:10030
    "Annie flew back to London for a few days to spend Christmas with her family — same with Nova and Luna.":
        "Annie flew back to London for a few days to spend Christmas with our grandparents, while Nova and Luna have family visiting for the holidays."

    # OS script9:10117
    "Last Christmas, I had a cold kebab in the kitchen while my dad passed out on the couch in the middle of his tenth beer.":
        "Last Christmas, Annie and I had cold kebabs in the kitchen while our dad passed out on the couch in the middle of his tenth beer."

    # OS script9:10424
    "Christmas never felt special to me.":
        "We never really celebrated it. Annie still enjoys the idea of it, but for me, Christmas never felt very special."

    # OS script9:10706 chat:626
    "But I really gotta go now or my dad will get mad {image=images/MENUS/e_tongue2.png}":
        "But I really gotta go now or grandpa will get mad {image=images/MENUS/e_tongue2.png}"

    # OS script9:12870
    "I’ve never had a Christmas dinner like this before, Nan.":
        "I wish Annie was here for this, she's missing out on quite the feast!"

    # OS script9:12871
    "Feels really special.":
        "We’ve never had a Christmas dinner like this before, Nan. Feels really special."

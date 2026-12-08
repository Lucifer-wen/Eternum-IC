################################################################################
# Eternum-IC map  ·  group `mom`  ·  ch08
# Nancy as Mom, Penelope and Dalia as older sisters
# Format: see core/syntax.rpy
################################################################################

icmod map mom:

    # v0.8 script8.rpy

    # BM script8:662
    "I was trying to focus on Nancy's house, but I still appeared on the same exact spot where I left. Maybe I need more practice?":
        "I was trying to focus on my house, but I still appeared on the same exact spot where I left. Maybe I need more practice?"

    # BM script8:794
    "Turns out... I decided to pick up a couple of pizzas for Nancy and me.":
        "Turns out... I decided to pick up a couple of pizzas for my mom and me."

    # BM script8:2058
    "NANCY!":
        "MOM!"

    # ========== START Stanley Parable ==========
    # Some of these lines have voiceovers that we can't change
    # just have to deal with it
    # voiceover lines marked with {VO}

    # BM script8:3103 {VO}
    #   nvm, this one isn't necessary
    #"{cps=15}Ten long years had passed since he and his friends gathered the ten Gems of Doom... yet, the sense of powerlessness that had overtaken him since then still lingered.":
    #    "{cps=15}Ten long years had passed since he, his friends, and his family gathered the ten Gems of Doom... yet, the sense of powerlessness that had overtaken him since then still lingered.",

    # BM script8:3455 (p)
    # Overwritten by BM script:2452 (d), okay
    # "Hey [mc]!" -> "Hey bro!"

    # BM script8:3458
    "{i}Listen, I was just calling to see if you've heard anything about my mom. I haven't heard from her in a few months.":
        "{i}Listen, I was just calling to see if you've heard anything about Mom. I haven't heard from her in a few months."

    # BM script8:3460
    "What...? There's no power in this world strong enough to stop Nancy from talking to her daughters.":
        "What...? There's no power in this world strong enough to stop Mom from talking to her kids."

    # BM script8:3470
    "Was that Penelope Carter?!":
        "Was that your sister, Penelope [lastname]?!"

    # BM script8:3787
    "The one and only... PENELOPE CARTER!":
        "The one and only... PENELOPE [lastname!u]!"

    # BM script8:3911
    "Dalia?! Is that you?!":
        "Daly?! Is that you?!"

    # BM script8:3981 {VO}
    "{cps=16}However...{cps=1.5} {cps=16}the call from Dalia Carter sparked a glimmer of hope within him, so he decided to head to the coffee area and wait for her.{cps=1} {cps=16}This...{cps=1.4} {cps=16}was his chance.":
        "{cps=16}However...{cps=1.5} {cps=16}the call from Dalia [lastname] sparked a glimmer of hope within him, so he decided to head to the coffee area and wait for her.{cps=1} {cps=16}This...{cps=1.4} {cps=16}was his chance."

    # BM script8:4058 (d)
    "Remember when we were foolin' around in Kredon...?":
        "Remember when we were foolin’ around in Kredon? Doin’ things no brother and s-sister should be doin’...?"

    # BM script8:4071 (d)
    "Fuck me, [mc]...":
        "Fuck me, brother..."

    # BM script8:4087 {VO}
    "{cps=17}Our hero was unable to resist the sight of his old friend's ample bosom and alluring figure.{cps=0.6} {cps=16}Overwhelmed by desire, he accepted her offer and surrendered himself to her embrace.":
        "{cps=17}Our hero was unable to resist the sight of his sister's ample bosom and alluring figure.{cps=0.6} {cps=16}Overwhelmed by desire, he accepted her offer and surrendered himself to her embrace."

    # ========== END Stanley Parable ==========

    # BM script8:4719
    "Ah, a very smart choice, [mc]... always making the most of every situation. I expected no less!":
        "Ah, a very smart choice, my boy... always making the most of every situation. I expected no less from my son!"

    # BM script8:4885 {inject}
    # Bonus Mod
    # Multi Mod
    "And how about you, Nancy? Have you ever caught Dalia or Penny... you know, giving in to their impulses?":
        "And how about you, Mom? Have you ever caught Dalia or Penny... you know, giving in to their impulses? " at script8:4885 or script8:4967 or script8:4913:
            mc "Oh, and the one time you burst into MY room doesn’t count, I was just getting dressed!"

    # BM script8:5016
    "And honestly, I had some reservations at first, but now I don't regret it one bit.":
        "And honestly, I had a lot of reservations at first, but now I don't regret it one bit."

    # BM script8:5018
    "N-Nancy...?":
        "M-Mom...?"

    # BM script8:5025
    "WHEN?":
        "B-{w=0.2}but... {sc=3}{w=0.8}{size=40}AREN'T YOU{sc=5}{w=0.5}{size=50}{i}HIS {b}MOM?!"

    # BM script8:5027
    "A few weeks ago.":
        "Indeed. It was something we both desired."

    # BM script8:5031
    "Holy shit, I-I really didn't expect that.":
        "Holy shit, that-that's {i}insane{/i}. I-I really didn't expect that."

    # BM script8:5033
    "*Giggles* Don't worry, I won't get in your way.":
        "*Giggles* Does it bother you? And don't worry, I won't get in your way."

    # BM script8:5211
    "I think I should keep my distance from Nancy, [mc].":
        "I think I should keep my distance from your mother, [mc]."

    # BM script8:5527
    "*Pulling Nancy towards you* Hmph...":
        "*Pulling your mother towards you* Hmph..."

    # BM script8:5558
    "How are you still tight after giving birth to two children...?":
        "How are you still tight after giving birth to three children...?"

    # BM script8:5692
    "My balls are about to explode, but... I still think we can give Nancy one last ride.":
        "My balls are about to explode, but... I still think we can give my mom one last ride."

    # BM script8:5695
    "Come here, Nan...":
        "Come here, Mom..."

    # BM script8:5709
    "This is completely surreal. I'm fucking two stunning red-haired goddesses at the same time.":
        "This is completely surreal. I'm fucking two stunning red-haired goddesses at the same time. And one of them's my mother!"

    # BM script8:5803
    # exact line used for both Nancy and Nova so can't change without labelmod
    #"*Cumming* Y-Yeeah, take it all, babe...":
    #    "*Cumming* Y-Yeeah, take it all, Mom...",

    # BM script8:6983 (l)
    # BA/N: leaving this here for the future when we learn what exactly Luna's vision was
    # "(And I... actually seemed to be enjoying myself in that vision. We all were. Which is... strange. I've almost always seen bad things.)":
    #     "(And I... actually seemed to be enjoying myself in that vision. We all were. Which is... strange. I've almost always seen bad things.)",

    # BM script8:8077
    "Oh... well, I didn't buy mine either. Nancy did.":
        "Oh... well, I didn't buy mine either. My mom did."

    # BM script8:8078
    "My... nanny. She got it for my birthday.":
        "She got it for my birthday."

    # BM script8:10132
    "Where'd you find yourself a man like that?":
        "I need to find myself a man like that."

    # BM script8:10141 {inject}
    # Bonus Mod
    # Multi Mod
    "*Chuckles* Seems reasonable to me.":
        "*Chuckles* Seems reasonable to me." at script8:10141 or script8:10282 or script8:10170:
            d "Do you... want to try asking him out?"
            mil "Nah, I prefer dating people I don’t know from work."
            mil "And it feels like he’s got someone on his mind lately."

    # BM script8:10167
    "Hey, Dalia, I'm done over here!":
        "Hey, Dal, I'm done over here!"

    # BM script8:10356, also overwrites script8:10397, script8:10420
    "It's just some silly gift for... a very special girl.":
        "It's just some silly gift for... my very special sister."

    # BM script8:10353
    "Thank you so much, [mc]. You're the best.":
        "Thank you so much, bro. You're the best."

    # BM script8:10393 {specific}
    # Excludes script8:10416 (d) and script9:19240 (l)
    # Bonus Mod
    # Multi Mod
    "Thank you so much, [mc].":
        "Thank you so much, bro." at script8:10393 or script8:10534 or script8:10422

    # BM script8:10609 (x)
    "You know Nancy's offer still stands, right?":
        "You know my mom's offer still stands, right?"

    # BM script8:11966
    "Your abs are looking good, Dalia.":
        "Your abs are looking good, Daly."

    # BM script8:12123
    "I... usually just eat whatever Nancy cooks.":
        "I... usually just eat whatever my mom cooks."

    # BM script8:12254
    "*Giggles* You get carried away too easily, [mc].":
        "*Giggles* You get carried away too easily, brother."

    # BM script8:12261
    "In the end I’m gonna start thinking you’re actually into me, Dalia...":
        "In the end I’m gonna start thinking you’re actually into me, sister..."

    # BM script8:12308
    # BA/N: Added bc relation was never mentioned around Jerry, if I missed it than need to redo this line
    "That's... a little embarrassing.":
        "That's... a little embarrassing. Shit, does Jerry know we're related?"

    # BM script8:12363
    "Damn... that took a sad turn all of a sudden.":
        "It doesn't seem like he’s figured out that Dalia and I are related at least, but damn... that took a sad turn all of a sudden."

    # BM script8:12858
    "My dad left before I was even born, you fucking idiot.":
        "My dad left when I was a kid, you fucking idiot."

    # BM script8:13437
    "You think Nancy wants to play the role of some sort of intermediary? Because she wants it too?":
        "You think this... {i}Mom{/i} wants to play the role of some sort of intermediary? Because she wants it too?"

    # BM script8:13458
    "But anyway, thank you for listening, I guess.":
        "But anyway, thank you for listening, I guess. And please keep this conversation private!"

    # BM script8:14697
    "Hey, hey... what's wrong, Dal? Are you okay?":
        "Hey, hey... what's wrong, sis? Are you okay?"

    # BM script8:14906
    "Thank you for... humoring me with my ramblings, [mc].":
        "Thank you for... humoring me with my ramblings, bro."

    # BM script8:14910
    "I also love spending time with you, Dalia.":
        "I also love spending time with you, sis."

    # BM script8:14913
    # BA/N: Disabled for seriousness
    #"Do you like me, [mc]?":
    #    "Do you like me, bro?",

    # BM script8:14926
    "Are you okay, Dalia...?":
        "Are you okay, Dal...?"

    # BM script8:14956
    "I mean, like me like... “ah, yeah, she's hot. I like her... butt”?":
        "I mean, like me like... “of course, she's my sister”?"

    # BM script8:14957
    "Or like me, like...":
        "Or like me, like... “ah, yeah, she's hot–”"

    # BM script8:14971
    "You mean... love me... like a good friend? Or like a sister?":
        "You mean... love me... as your sister?"

    # BM script8:15007
    "Yeah, you're smoking hot, but no, I didn't come looking for you because of your “butt”.":
        "Yeah, you're smoking hot, but no, I didn't come looking for you because of your “butt”. It doesn't matter that you're my sister."

    # BM script8:15137
    "I know you love it, Dalia, you can't fool me...":
        "I know you love it, sis, you can't fool me..."

    # BM script8:15138
    "Me? You've been watching too much porn, [mc].":
        "Me? You've been watching too much porn, bro."

    # BM script8:15149
    "How is a cute little kiss not enough? You're getting so greedy, [mc]...":
        "How is a cute little kiss not enough? You're getting so greedy, brother..."

    # BM script8:15179
    # Overwritten by BM script6:10667, okay
    # "Oh, Dalia..." -> "Oh, Dal..."

    # BM script8:15193
    "Fuck yes, babe...":
        "Fuck yes, sis..."

    # BM script8:15236
    #"O-Oohhh baby, yeah...":
    #    "O-Oohhh sis, yeah...",

    # BM script8:15245
    "Aghh... you're the best, Dalia...":
        "Aghh... you're the best, sis..."

    # BM script8:15314
    "*Panting* O-OOH D-D-DALIA, HANG IN RIGHT THERE...":
        "*Panting* O-OOH D-D-DALY, HANG IN RIGHT THERE..."

    # BM script8:15357
    "You're a horny dog, [mc]. Don't you ever run out of fuel?":
        "You're a horny dog, bro. Don't you ever run out of fuel?"

    # BM script8:15374
    "You're underestimating the amount of “energy” you just unloaded a minute ago, [mc].":
        "You're underestimating the amount of “energy” you just unloaded a minute ago, brother."

    # BM script8:15410
    "As you expected, just the sight of Dalia baring herself before you and the thoughts of what you'd do to her make you hard again in an instant.":
        "As you expected, just the sight of your sister baring herself before you and the thoughts of what you'd do to her make you hard again in an instant."

    # BM script8:15435
    "*Whispers* Do you want to {i}fuck{/i} me, [mc]...?":
        "*Whispers* Do you want to {i}fuck{/i} me, [mc]...? Do you want to fuck your sister...?"

    # BM script8:15436
    "My god, Dalia, I do...":
        "My god, sis, I do..."

    # BM script8:15467
    "OH, BABE, YES...":
        "OH, DALIA, YES..."

    # BM script8:15506
    "O-Oh Dalia, I've been waiting for this forever...":
        "O-Oh sis, I've been waiting for this forever..."

    # BM script8:15521
    "Agghhh... oh [mc]...":
        "Agghhh... oh bro..."

    # BM script8:15525
    "You have no idea how good your pussy is making me feel right now, Dalia...":
        "You have no idea how good your pussy is making me feel right now, sis..."

    # BM script8:15527
    "*Moans* AAAAAhhh... [mc]...":
        "*Moans* AAAAAhhh... bro..."

    # BM script8:15551
    #"[mc], I'm gonna cum...":
    #    "Brother, I'm gonna cum...",

    # BM script8:15555
    "[mc], I'm cumming...":
        "Bro, I'm cumming..."

    # BM script8:15558
    "You d-don't have to hold back, Dalia.":
        "You d-don't have to hold back, sis."

    # BM script8:15590
    "*Panting* I-I want you to make me cum again, [mc]...":
        "*Panting* I-I want you to make me cum again, bro..."

    # BM script8:15604
    "*Moans* I-I want you to be the only one t-to ever have me, [mc]...":
        "*Moans* I-I want you to be the only one t-to ever have me, bro..."

    # BM script8:15663
    "O-Ohh, fuck, Dalia...":
        "O-Ohh, fuck, sis..."

    # BM script8:15671
    "*Panting* That the childhood friend I used to p-play with would end up ramming her p-perfect, huge ass down on my cock...":
        "*Panting* That my sister would end up ramming her p-perfect, huge ass down on my cock..."

    # BM script8:15673
    "*Giggling breathlessly* That the idiot who m-moved back in with us w-would...":
        "*Giggling breathlessly* That my idiot brother who m-moved back in with us w-would..."

    # BM script8:15675
    "Oh fuck, I'm cumming again, [mc]...":
        "Oh fuck, I'm cumming again, bro..."

    # BM script8:15694
    "Fuck, we can't stop now, Dal...":
        "Fuck, we can't stop now, sis..."

    # BM script8:15711
    "*Panting* Oh sweet L-Lord, [mc]...":
        "*Panting* Oh sweet L-Lord, bro..."

    # BM script8:15765
    "F-F-FUCK ME, [mc]...":
        "F-F-FUCK ME, BRO..."

    # BM script8:15767
    "*Panting* Oh, babe...":
        "*Panting* Oh, sis..."

    # BM script8:15768
    "*Panting* Y-Your pussy's pure fucking magic, Dalia...":
        "*Panting* Y-Your pussy's pure fucking magic, Dal..."

    # BM script8:15834
    "You sound exhausted, Dalia.":
        "You sound exhausted, sis."

    # BM script8:15862
    "Well, I don't know, then I just thank my mom for making me the way I am.":
        "Well, I don't know, then I just thank Mom for making me the way I am."

    # BM script8:16065 {inject}
    # Bonus Mod
    # Multi Mod
    "T-That was awkward.":
        "T-That was awkward." at script8:16065 or script8:16242 or script8:16098:
            show gd 146
            d "Does... Does Jerry remember we’re siblings?" with dis
            show gd 145
            mc "When I talked to him earlier, it didn’t seem like he knew."
            mc "We should probably be more careful around him though. I’ll order him to keep this a secret."
            show gd 152
            d "O-Okay. So we should be safe for now." with dis06

    # BM script8:16303 (x)
    "(Hmm, yeah.)":
        "(Imagine her face if I tell her it was with my brother.)"

    # BM script8:16306 (p)
    "(Or maybe Sissy too...?)":
        "(Sissy would freak out if she found out...)"

    # -----------------------------------------

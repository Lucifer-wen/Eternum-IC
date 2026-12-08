################################################################################
# Eternum-IC map  ·  group `mom`  ·  ch07
# Nancy as Mom, Penelope and Dalia as older sisters
# Format: see core/syntax.rpy
################################################################################

icmod map mom:

    # v0.7 script7.rpy

    # BM script7:19
    "I know you've been fooling around with the WRE with your peculiar group of... {i}friends.":
        "I know you've been fooling around with the WRE with your peculiar group of... {i}friends{/i} and {i}family{/i}."

    # BM script7:422 (d)
    "*Snorts* Don't worry, I'm kidding, I'm kidding!":
        "*Snorts* Don't worry, I'm kidding, I'm kidding! He {i}is{/i} your brother, after all."

    # BM script7:727 (n)
    "About anything.":
        "About {i}anything{/i}."

    # BM script7:905
    "Penelope Carter plays Eternum!":
        "Penelope [lastname] plays Eternum!"

    # BM script7:1031 (no)
    "*Hyperventilating* I left my drawing utensils at the Carter house last time I was there!":
        "*Hyperventilating* I left my drawing utensils at the [lastname] house last time I was there!"

    # BM script7:2489
    "You raise your gaze from Penelope's chest to meet her eyes, finding her staring at you in a bemused manner.":
        "You raise your gaze from your sister's chest to meet her eyes, finding her staring at you in a bemused manner."

    # BM script7:2931 (menu)
    "She's not my wife":
        "She's my sister"

    # BM script7:2932
    "Uhh... well, she's not my wife, but... alright, let's do it.":
        "Uhh... well, she's actually my sister, but... alright, let's do it."

    # BM script7:2936 (menu)
    # l9/N: Changed to be fully compatible with and without either walkthrough
    # BA/N: Disabled, reverted back to original text upon suggestion
    # "She's not my wife, yet":
    #     "{color=[walk_points]}She's my sister... [penelope_pts]",

    # BM script7:2937
    # BA/N: Disabled, upon suggestion
    # "Well, she's not my wife {i}yet{/i}, but... alright, let's do it.":
    #     "Well, she's my sister and not my wife {i}yet{/i}, but... alright, let's do it.",

    # BM script7:4111 (d)
    "Nice job, [mc].":
        "Nice job, bro."

    # BM script7:4186
    "Come on, Dalia!":
        "Come on, sis!"

    # BM script7:4702 (p) {specific}
    # Excludes script7:4670 (l)
    # Bonus Mod
    # Multi Mod
    "Be careful.":
        "Be careful, little brother." at script7:4702 or script7:4732 or script7:4718

    # ========== START harem thoughts ==========

    # BM script7:7396 {inject}
    # Bonus Mod
    # Multi Mod
    "Hmm, I wonder what the gang at school would say if they knew me and Luna, Dalia, Annie, or Alex are a little more than just “pals”.":
        "Hmm, I wonder what the gang at school would say if they knew me and Luna, Dalia, Annie, or Alex are a little more than just “pals”." at script7:7396 or script7:7452 or script7:7454:
            mct "Well, Dalia’s my sister so that’d be a whole scandal instead. As for the others..."

    # BM script7:7398 {inject}
    # Bonus Mod
    # Multi Mod
    "Hmm, I wonder what the gang at school would say if they knew me and Luna, Dalia, or Annie are a little more than just “pals”.":
        "Hmm, I wonder what the gang at school would say if they knew me and Luna, Dalia, or Annie are a little more than just “pals”." at script7:7398 or script7:7454 or script7:7456:
            mct "Well, Dalia’s my sister so that’d be a whole scandal instead. As for the others..."

    # BM script7:7400 {inject}
    # Bonus Mod
    # Multi Mod
    "Hmm, I wonder what the gang at school would say if they knew me and Luna, Dalia, or Alex are a little more than just “pals”.":
        "Hmm, I wonder what the gang at school would say if they knew me and Luna, Dalia, or Alex are a little more than just “pals”." at script7:7400 or script7:7456 or script7:7458:
            mct "Well, Dalia’s my sister so that’d be a whole scandal instead. As for the others..."

    # BM script7:7402 {inject}
    # no change here, leaving for copy-paste purposes
    #"Hmm, I wonder what the gang at school would say if they knew me and Luna, Annie, or Alex are a little more than just “pals”.":[
    #    ("Hmm, I wonder what the gang at school would say if they knew me and Luna, Annie, or Alex are a little more than just “pals”.","script7:7402",[
    #        'mct "no change"',
    #    ]),
    #
    #    # Bonus Mod script7:7458
    #
    #    # Multi Mod script7:7460
    #],

    # BM script7:7404 {inject}
    # Bonus Mod
    # Multi Mod
    "Hmm, I wonder what the gang at school would say if they knew me and Dalia, Annie, or Alex are a little more than just “pals”.":
        "Hmm, I wonder what the gang at school would say if they knew me and Dalia, Annie, or Alex are a little more than just “pals”." at script7:7404 or script7:7460 or script7:7462:
            mct "Well, Dalia’s my sister so that’d be a whole scandal instead. As for the others..."

    # BM script7:7425 {inject}
    # BA/N: technically this wouldn't work if you're not on any of the incest routes but don't feel like making a labelmod to add if statement just for this
    #    but also why would you be playing an incest mod without following at least one incest path right?
    # Bonus Mod
    # Multi Mod
    "I mean... I'm not “officially” dating anyone, and no one's popped the exclusive question, so... I'm not doing anything wrong, am I...?":
        "I mean... I'm not “officially” dating anyone, and no one's popped the exclusive question, so... I'm not doing anything wrong, am I...?" at script7:7425 or script7:7481 or script7:7483:
            mct "Besides the incest... but if we both want it, then it’s fine, right?"

    # ========== END harem thoughts ==========

    # BM script7:7739
    "You look incredible, Penny.":
        "You look incredible, sis."

    # BM script7:7766
    "I've come to recognize that horndog expression by now, [mc].":
        "I've come to recognize that horndog expression by now, little bro."

    # BM script7:7863
    "(You know that all this teasing with him isn't right.)":
        "(You know that all this teasing with your brother isn't right.)"

    # BM script7:7963
    "I mean... of course I like him, but not in that way, you know?":
        "I mean... of course I like him, he's my little brother, but not in {i}that{/i} way, you know?"

    # BM script7:8017
    "Penelope Carter is my bestie.":
        "Penelope [lastname] is my bestie."

    # BM script7:8137
    "What are you talking about, he's not my step-anything.":
        "What are you talking about? He's not my step-brother, he's my actual brother."

    # BM script7:8139
    "Well, I know, but didn't you practically grow up around him?":
        "Wait, really? I thought he only stayed with you for a little while."

    # BM script7:8140
    "You even mentioned babysitting him when your mom had to work.":
        "And didn't you mention babysitting him when your mom had to work?"

    # BM script7:8142
    "That literally only happened once, and... yeah, so what?":
        "Isn't that a normal thing to do as a big sister?"

    # BM script7:8143
    "That was ages ago.":
        "And besides, that was ages ago."

    # BM script7:8195
    "(But the trouble it'd cause...)":
        "(But in the end we’re still siblings. It’d cause so much trouble...)"

    # BM script7:8202
    "(You can't be fixated on [mc] like some teenage crush, Penny. There's plenty more fish in the sea!)":
        "(You can’t be fixated on your own younger brother like some teenage crush, Penny. There’s plenty more fish in the sea!)"

    # BM script7:8256
    "(We're just two friends goofing around.)":
        "(We're just two siblings goofing around.)"

    # BM script7:8338
    "{sc=2}PENELOPE{w=.5} P. {w=.5}CARTER.{/sc}":
        "{sc=2}PENELOPE{w=.5} P. {w=.5}[lastname!u].{/sc}"

    # BM script7:8378
    "Ohh... you brought your photographer friend!":
        "Ohh... you brought your brother again!"

    # BM script7:8454
    "I'm [mc] [lastname] – Penelope Carter's representative.":
        "I'm [mc] [lastname] – Penelope [lastname]'s representative."

    # BM script7:8736
    "P-Penelope Paige Carter.":
        "P-Penelope Paige [lastname]."

    # BM script7:8840
    "Penelope Paige Carter.":
        "Penelope Paige [lastname]."

    # BM script7:9257
    "I'm glad I have a friend who I trust and with whom I can do these kinds of things, [mc].":
        "I'm glad I have someone who I trust and with whom I can do these kinds of things, [mc]."

    # BM script7:9319
    "*Sitting on the car* Are you okay? Your mind seems to be elsewhere, [mc].":
        "*Sitting on the car* Are you okay, bro? Your mind seems to be elsewhere."

    # BM script7:9372
    # Overwritten by BM script9:12109, okay?
    # "Oh, Penny..." -> "Oh, sis..."

    # BM script7:9384 {inject}
    # Bonus Mod
    # Multi Mod
    "I tried to stop... but I couldn't.":
        "We're siblings. We can’t be doing these things." at script7:9384 or script7:9448 or script7:9442:
            p "So I tried to stop... but I couldn’t."

    # BM script7:9386
    "That I would stop thinking about you 24/7.":
        "That I would stop thinking about you like this 24/7... thinking these thoughts about my own little brother."

    # BM script7:9389
    "*Biting her lip* F-FUCK, this isn't working, [mc].":
        "*Biting her lip* F-FUCK, bro, this isn't working."

    # BM script7:9439
    "And we could go back to being our regular selves.":
        "And we could go back to being our regular selves. Being regular brother and sister."

    # BM script7:9469
    "S-Shit... this is crazy, [mc].":
        "S-Shit... this is crazy, bro."

    # BM script7:9470 {inject}
    # Bonus Mod
    # Multi Mod
    "We're crazy.":
        "We're both crazy." at script7:9470 or script7:9534 or script7:9528:
            mc "*Chuckles* We share the same blood after all..."

    # BM script7:9491
    "Holy fuck, [mc], that feels...":
        "Holy fuck, bro, that feels..."

    # BM script7:9497
    "Ooh PENNY....":
        "Ooh SIS...."

    # BM script7:9502
    "I'm having sex with her. I'm fucking Penelope Carter.":
        "I'm having sex with her. I'm fucking my big sister."

    # BM script7:9505
    "*Moaning* Aaaghhh, [mc]...":
        "*Moaning* Aaaghhh, bro..."

    # BM script7:9507
    "*Giggles* Oh y-yeah? You thought about this...? Thought about fucking little old me?":
        "*Giggles* Oh y-yeah? You thought about this...? Thought about fucking your big sister?"

    # BM script7:9518
    "Jesus Christ, that feels good, Penny...":
        "Jesus Christ, that feels good, sis..."

    # BM script7:9526
    "*Groaning* F-Fuck, you're so fucking big, [mc]...":
        "*Groaning* F-Fuck, you're so fucking big, bro..."

    # BM script7:9532
    "Try it for me, baby girl...":
        "Try it for me, sis..."

    # BM script7:9548
    "O-Oh Penny...":
        "O-Oh sis..."

    # BM script7:9555
    "You're asking for a lot there, Penny...":
        "You're asking for a lot there, sister..."

    # BM script7:9568
    "O-Oh my god, [mc], you're stretching me out so much...":
        "O-Oh my god, bro, you're stretching me out so much..."

    # BM script7:9569
    "Y-You're taking it like a pro, Penny...":
        "Y-You're taking it like a pro, sis..."

    # BM script7:9578
    "*Panting* F-Fuck, I'm getting tired, [mc]...":
        "*Panting* F-Fuck, I'm getting tired, bro..."

    # BM script7:9596
    "Fuck me hard, [mc]...":
        "Fuck me hard, bro..."

    # BM script7:9600
    "*Panting* I-I'm gonna cum so hard, [mc]...":
        "*Panting* I-I'm gonna cum so hard, bro..."

    # BM script7:9674
    "C’mon... you were talking such a big game earlier, [mc]...":
        "C’mon... you were talking such a big game earlier, little brother..."

    # BM script7:9689
    "*Panting* I just can't stop, Penny...":
        "*Panting* I just can't stop, sis..."

    # BM script7:9694
    #"{sc=2}SWEET LORD, [mc!u]...{/sc}":
    #    "{sc=2}SWEET LORD, BROTHER...{/sc}",

    # BM script7:9719
    "O-Oh my god, Penny...":
        "O-Oh my god, sis..."

    # BM script7:9757
    "AAAAAAARGHHH, fuck, PENNY...":
        "AAAAAAARGHHH, fuck, SIS..."

    # BM script7:9773
    "*Panting* Fuck, [mc]... don't you ever run out of stamina?":
        "*Panting* Fuck, bro... don't you ever run out of stamina?"

    # BM script7:9794
    "Your tits are the fucking best I've ever seen in my life, Penny, but goddamn, this butt of yours deserves some attention too...":
        "Your tits are the fucking best I've ever seen in my life, sis, but goddamn, this butt of yours deserves some attention too..."

    # BM script7:9803
    "*Panting* Oh dear Lord, y-your pussy is so fucking tight, Penny...":
        "*Panting* Oh dear Lord, y-your pussy is so fucking tight, sis..."

    # BM script7:9826
    "Crush me against this car, [mc]...":
        "Crush me against this car, bro..."

    # BM script7:9828
    "Oh yeah, Penny...":
        "Oh yeah, sis..."

    # BM script7:9870
    "I-I'm at my limit, Penny...":
        "I-I'm at my limit, sis..."

    # BM script7:9889
    # BA/N: Disabled for seriousness
    #"*Whispering* S-Shit, Penny, keep it down! We need to leave!":
    #    "*Whispering* S-Shit, sis, keep it down! We need to leave!",

    # BM script7:9898
    # BA/N: Disabled for seriousness
    #"G-G-Ggggghhhh... P-Pennyyy s-stay quieeeeet...":
    #    "G-G-Ggggghhhh... S-Siiiiiiissssss s-stay quieeeeet...",

    # BM script7:9986
    "You can feel how Penelope orgasms again at the same time as you finish unloading an insane amount of jizz deep inside her warm vagina.":
        "You can feel how Penelope orgasms again at the same time as you finish unloading an insane amount of jizz deep inside your sister's warm vagina."

    # BM script7:9987
    "*Whispering* Oh, Penny...":
        "*Whispering* Oh, sis..."

    # BM script7:10027
    #"*Panting* Oh god, Penny...":
    #    "*Panting* Oh god, sis...",

    # BM script7:10283 chat:917 and chat:918 (p)->(d)
    "I'm proud of my hot sissy":
        "I'm proud of our hot sissy"

    # BM script7:10311
    "*Turning around* Ah, good morning Na-":
        "*Turning around* Ah, good morning Mo-"

    # BM script7:10314
    "*Gulps* N-Nancy.":
        "*Gulps* M-Mom."

    # BM script7:10371
    #"Yeah, we're all {i}really{/i} lucky to have you as our friend.":
    #    "Yeah, they're all {i}really{/i} lucky to have you as their friend.",

    # BM script7:10409
    "I can see where Penny inherited her love for teasing me.":
        "I can see where Penny and I got our love for teasing."

    # BM script7:10483
    "And join Nancy on The New World server.":
        "And join my mom on The New World server."

    # BM script7:10726
    "Sooo... should we log in now? Nancy must be waiting for us already.":
        "Sooo... should we log in now? My mom must be waiting for us already."

    # -----------------------------------------

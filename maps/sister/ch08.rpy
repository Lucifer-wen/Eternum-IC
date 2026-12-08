################################################################################
# Eternum-IC map  ·  group `sister`  ·  ch08
# Annie as sister - used by "Annie as Sister" alone
# Format: see core/syntax.rpy
################################################################################

icmod map sister:

    # v0.8 script8.rpy

    # OS script8:4222
    "Come on, [mc], I need you to catch on quickly! We're running out of time.":
        "Come on, bro, I need you to catch on quickly! We're running out of time."

    # OS script8:4231
    "Thank you for making me look so adorable!":
        "Thank you for making me look so adorable, bro!"

    # OS script8:4278
    #"There's no time to hesitate, [mc]!":
    #    "There's no time to hesitate, bro!",

    # OS script8:6521 (n) {inject}
    # Bonus Mod
    # Multi Mod
    "If you ever hurt Nova, Annie, Luna, or Alex... I'll be seriously mad at you, young man.":
        "If you ever hurt Nova, Luna, or Alex... I'll be seriously mad at you, young man. Not to mention Annie... " at script8:6521:
            show gp 84
            n "I won’t judge you two, but she’s still your sister, so be especially careful with her." with dis12
            show gp 85
            mc "Of course I will."
        "If you ever hurt Nova, Luna, or Alex... I'll be seriously mad at you, young man. Not to mention Annie..." at script8:6624 or script8:6549:
            show gp 84
            n "I won’t judge you two, but she’s still your sister, so be especially careful with her." with dis12
            show gp 85
            mc "Of course I will."

    # OS script8:6969
    "(She's definitely going on a date with [mc].)":
        "(She's definitely going on a date with [mc]. Her own twin brother!)"

    # OS script8:6983 (l)
    # BA/N: leaving this here for the future when we learn what exactly Luna's vision was
    # "(And I... actually seemed to be enjoying myself in that vision. We all were. Which is... strange. I've almost always seen bad things.)":
    #     "(And I... actually seemed to be enjoying myself in that vision. We all were. Which is... strange. I've almost always seen bad things.)",

    # OS script8:7092
    "It's straightforward yet stylish, giving off a confident vibe. It shows you're not desperate but also considerate enough to dress well for a date with someone who's been your second-best friend for so many years.":
        "It's straightforward yet stylish, giving off a confident vibe. It shows you're not desperate but also considerate enough to dress well for a date with someone who's been your second-best friend your entire life."

    # OS script8:7098
    # Original non-inject version for safekeeping
    #"Hey, don’t sweat it. I already told you, it gives you a mysterious, sexy vibe.":
    #    "Hey, don’t sweat it. I already told you, it gives you a mysterious, sexy vibe.{p}And in any case, no worries — Annie’s going to look at you with those lovey-dovey eyes of hers, so she’ll only see the good stuff.",

    # OS script8:7099
    # Original non-inject version for safekeeping
    #"And in any case, no worries — Annie’s going to look at you with those lovey-dovey eyes of hers, so she’ll only see the good stuff.":
    #    "Which is still strange to think about since you’re twins, but... You two mean a lot to me, and I know how much you mean to each other.{p}So, I just want to tell you again that I’ll always support you two.",

    # OS script8:7099 {inject}
    # Bonus Mod
    # Multi Mod
    "And in any case, no worries — Annie’s going to look at you with those lovey-dovey eyes of hers, so she’ll only see the good stuff.":
        "And in any case, no worries — Annie’s going to look at you with those lovey-dovey eyes of hers, so she’ll only see the good stuff." at script8:7099 or script8:7208 or script8:7127:
            show gf 35
            c "Which is still {i}really{/i} strange to think about since you’re actual twins, but..."
            c "Honestly, I probably could’ve seen it coming. I know how first-hand just much you two mean to each other."
            show gf 36
            c "So I just want to tell you again that you and Annie are my best friends, and I’ll always support you two." with dis08

    # OS script8:7101 {specific}
    # Excludes script4:2443 (d). original backup line saved just in case
    #"*Chuckles* Thanks, bro. I appreciate it.",
    # Bonus Mod
    # Multi Mod
    "*Chuckles* If you say so...":
        "*Chuckles* Thanks, man. I appreciate it a lot. I'm sure Annie would, too." at script8:7101 or script8:7210 or script8:7129

    # OS script8:7205
    #"[mc], over here!":
    #    "Bro, over here!",

    # OS script8:7209
    "Ah, hey there!":
        "Ah, hey there, sis!"

    # OS script8:7398
    "Annie Winters and Luna Hernandez travel to the super scary Red Herring server and complete–":
        "Annie [lastname] and Luna Hernandez travel to the super scary Red Herring server and complete–"

    # OS script8:7569
    "A-Annie...?":
        "Uh sis...?"

    # OS script8:7622
    "*Turning around* Um... Annie...":
        "*Turning around* Um... sis..."

    # OS script8:7696
    "No one ever thought you were useless, Annie. But after this? D-Damn, even less so.":
        "No one ever thought you were useless, sis. But after this? D-Damn, even less so."

    # OS script8:7713
    "Bye, bye, [mc]!":
        "Bye, bye, bro!"

    # AS script8:7778
    "Why...? Come on, [mc], you've met up with Annie solo a hundred times, why the jitters now?!":
        "Why...? Come on, [mc], you always have dinner with Annie, why the jitters now?!"

    # ========== START label mod "menurestaurant_mod" backup ==========
    # Full replacement label to rewrite the flashback with Annie in the UK.
    # Below is a backup in case it doesn't trigger.
    # BA/N: Touched up the backup, ngl still a bit half-assed due to a bunch of short lines lol.

    # OS script8:8047
    "You said it yourself. It's just a meal with Annie, like it's been a hundred times over the past 10 years.":
        "You said it yourself. It's just another meal alone with Annie, like we’ve usually had these last 10 years."

    # OS script8:8051
    "Can't believe it's been that long already.":
        "Can't believe it's been that long since everything changed."

    # OS IncestLables:8077 labelmod override
    "Oh... well, I didn't buy mine either. My mom did.":
        "Oh... well, I didn't buy mine either. Nancy did."

    # OS IncestLables:8078 labelmod override
    "She got it for my birthday.":
        "My... nanny. She got it for my birthday."

    # OS script8:8116
    # "And I'm not really alone, my dad's inside this office registering our new address.":
    #    "And I'm not really alone, my dad's inside this office registering our new address.",

    # OS script8:8125
    "I live here too! My parents have a hotpot restaurant just around the corner! You and Annie should totally come someday!":
        "I live here too! My parents have a hotpot restaurant just around the corner! You should totally come someday! Hey, you wanna come too?"

    # OS script8:8127
    "Who's Annie?":
        "Who are you talking to?"

    # OS script8:8129
    "Annie from school!":
        "The girl!"

    # OS script8:8131
    "Oh... I don't know her. I just arrived here.":
        "Which girl?"

    # OS script8:8133
    "Oh... really? And then why is she here?":
        "The one behind you?"

    # OS script8:8140
    "Hi.":
        "Hey, Annie."

    # OS script8:8141
    "Are you Annie?":
        "Why aren't you with Grandpa anymore?"

    # OS script8:8144
    "*Whispering* Why isn't she talking...?":
        "Annie?"

    # OS script8:8146
    "*Whispering* I know her from school, but she never talks there either.":
        "Do you know each other?"

    # OS script8:8147
    "*Whispering* I think she's mute.":
        "*Whispering* Is she mute?"

    # OS script8:8155
    "I go to school with Chang. I'm Annie.":
        "I'm Annie, [mc]'s sister."

    # OS script8:8157
    "Hi Annie. I'm [mc].":
        "This is Chang, Annie."

    # OS script8:8159 {specific}
    # Excludes script5:1198 (l)
    # Bonus Mod
    # Multi Mod
    "Hi [mc].":
        "Hi Chang." at script8:8159 or script8:8278 or script8:8187

    # OS script8:8160
    "D-Did you...":
        "W-We just moved here..."

    # OS script8:8161
    "Did you move here?":
        "Did [mc] already tell you?"

    # OS script8:8162
    "Yep! From the US, with my dad.":
        "Yep! We're from the US."

    # OS script8:8167
    "You shouldn't be out here alone either, Annie.":
        "Nice to meet you, Annie."

    # OS script8:8168
    "You could be kidnapped. Or kidnapped and then sold.":
        "You said your grandpa is here too? I don't see him."

    # OS script8:8170
    "I'm not alone, my dad's over there.":
        "Grandpa's over there."

    # OS script8:8172
    "He's a businessman. He's doing business calls now.":
        "He's calling a bunch of people to help Dad with the papers and stuff."

    # OS script8:8174
    "We were gonna see the pandas at the zoo, but... he got a call. So I guess we’re not going anymore.":
        "He's taking too long so I got bored and came over here."

    # OS script8:8177
    "I like your... h-hair, American boy.":
        "Um... I like your.. s-shirt, Chang."

    # OS script8:8178
    "And your shirt.":
        "But you look better with it, [mc]!"

    # OS script8:8184
    "N-Not really. I mean... my mom doesn't let me watch it.":
        "Y-Yeah."

    # OS script8:8185
    "She says those Japanese cartoons aren't for kids.":
        "I like Sailor Moon."

    # OS script8:8187
    "Oh... too bad.":
        "She wanted to be Sailor Moon for Halloween."

    # OS script8:8189
    "No problem! Do you wanna play with us?! Let's meet at school tomorrow at lunch and pretend to be something we all know!":
        "Cool! Do you wanna play with us?! Let's meet at school tomorrow at lunch and pretend to be something we all know!"

    # OS script8:8192
    "My mom says superhero movies are too violent.":
        "I don't know that one."

    # OS script8:8199
    "Haven't seen it. My mom says witchcraft is the devil's work.":
        "Haven't seen it yet."

    # OS script8:8213
    "Wait... yes! I saw it at my uncle's house!":
        "Wait... yes! We saw it!"

    # OS script8:8264
    "Yeah, I should go before my dad gets mad too.":
        "Guess we still have to wait for Dad..."

    # OS script8:8265
    "Will you... will you be at school tomorrow?":
        "I can't wait for school tomorrow! Will you play with us, too?"

    # OS script8:8273
    "You won't ignore me there...?":
        "And if we don't see Chang, you'll still play with me? You won't leave me alone?"

    # OS script8:8275
    "Of course not. Why would I...?":
        "Of course. Why wouldn't I...?"

    # OS IncestLables:1592 labelmod override
    "I don’t want people to disappear again... like with Mom, and Dalia, and Penny...":
        "I don’t want people to disappear again... Mom left, and now we won't see Dalia, or Nancy, or Penny..."

    # OS script8:8279
    "Promise me we'll be friends!":
        "Promise me we'll be together forever!"

    # OS script8:8283
    "Friends.":
        "I'll always be by your side, sis."

    # OS script8:8284
    "Friends forever!":
        "Together forever!"

    # OS script8:8287
    "I'll leave now!":
        "I'll go see if Dad is done yet!"

    # OS script8:8288
    "See you tomorrow... [mc]!":
        "Wait here!"

    # OS script8:8293
    "They said there weren’t many kids around here, but it seems like it’s full of weird ones.":
        "We made a friend already... and Annie's starting to smile again..."

    # OS script8:8384
    "Sure thing! It's one Penelope recommended me.":
        "Sure thing! It's one Penny recommended me."

    # OS script8:8399
    "Actually, just before you got here, I was reminiscing about the day I met you and Chang.":
        "Actually, just before you got here, I was reminiscing about the day we arrived in Europe and met Chang."

    # OS script8:8403
    "By all means! When I moved to London, I felt like my life was falling apart. You and Chang turned everything around for me.":
        "By all means! When we moved to London, everything felt like it was falling apart. But Chang helped turn that around, and the two of us grew closer than ever."

    # OS script8:8418
    "And where was I going that day with my dad?":
        "And what were we waiting for?"

    # OS script8:8422 (menu)
    "To the movie theater":
        "For Chang's hotpot restaurant to open"

    # OS script8:8423
    "To the movie theater.":
        "For Chang's hotpot restaurant to open."

    # OS script8:8424 (menu)
    # l9/N: Changed to be fully compatible with and without either walkthrough
    # BA/N: Not sure why this was originally disabled, but I've reenabled it for the backup
    "To see the pandas at the zoo":
        "{color=[walk_points]}For Dad to finish the registration [annie_pts]"

    # OS script8:8425
    "To see the pandas at the zoo.":
        "For Dad to finish the registration."

    # OS script8:8426
    "Although... you had to cancel those plans.":
        "You bugged him over and over until he was done."

    # OS script8:8438 (menu)
    "To play mini golf":
        "For a bus to go see pandas at the zoo"

    # OS script8:8439
    "To play mini golf.":
        "For a bus to go see pandas at the zoo."

    # ========== END label mod "menurestaurant_mod" backup ==========

    # OS script8:8450
    "Alright, tell me about the first birthday we celebrated together, a couple of years after that.":
        "Alright, tell me what happened on our tenth birthday."

    # OS script8:8455 {inject}
    # Bonus Mod
    # Multi Mod
    "We couldn’t celebrate your birthday because you were sick, so we decided to do a joint birthday celebration three weeks later at Chang’s parents' restaurant.":
        "Dad tried to be considerate for once and plan us a big party, but in the end he didn't have the time to do anything." at script8:8455 or script8:8580 or script8:8483:
            a "So we had a late birthday celebration three weeks later at Chang’s parents’ restaurant."

    # OS script8:8497
    "D-Darn it, [mc].":
        "D-Darn it, bro."

    # OS script8:8569
    "After all these years, I think I can read you pretty well.":
        "We've been together our whole lives, I think I can read you pretty well."

    # OS script8:8617
    "Your answer could shape how the rest of tonight goes and... maybe even your relationship with Annie.":
        "Your answer could shape how the rest of tonight goes and... maybe even your relationship with your sister."

    # OS script8:8769
    #"*Standing up* Are you alright, Annie?":
    #    "*Standing up* Are you alright, sis?",

    # OS script8:8791
    "Nancy, Penny, Dalia, Luna, Alex, Nova...":
        "Luna, Alex, Nova, even Nancy, Penny, and Dalia..."

    # OS script8:8839
    #"I’m sorry, Annie. I swear I didn't–":
    #    "I’m sorry, sis. I swear I didn't–",

    # OS script8:8845
    "I'm so impressed, Annie.":
        "I'm so impressed, sis."

    # OS script8:9084
    "Annie Winters.":
        "Annie [lastname]."

    # OS script8:9155
    "The way you’re tracing your finger on my chest is kind of turning me on more than it should, Annie...":
        "The way you’re tracing your finger on my chest is kind of turning me on more than it should, sis..."

    # OS script8:9200
    "After so many years thinking I’d never be more than friends with Annie... it's finally happening.":
        "After so many years thinking we’d never be more than siblings... it's finally happening."

    # OS script8:9225
    "Phew... you sure know how to drive me crazy, Annie.":
        "Phew... you sure know how to drive me crazy, sis."

    # OS script8:9275
    "You climb on top of Annie, trailing passionate kisses along her neck as she moans softly in appreciation.":
        "You climb on top of your sister, trailing passionate kisses along her neck as she moans softly in appreciation."

    # OS script8:9292
    "You take a moment to contemplate Annie's plump, virgin pussy lips.":
        "You take a moment to contemplate your sister's plump, virgin pussy lips."

    # OS script8:9313
    "*Moans* Ohh mmmm-y-yes, [mc]...":
        "*Moans* Ohh mmmm-y-yes, bro..."

    # OS script8:9382, also overwrites script8:9494
    "*Tracing Annie's figure* Oh, babe...":
        "*Tracing Annie's figure* Oh, sis..."

    # OS script8:9451
    "*Sobbing* Maybe we're just not compatible.":
        "*Sobbing* Maybe... maybe this is a sign that it was wrong for us to be together after all."

    # OS script8:9515
    "*Panting* Ohh, [mc]...":
        "*Panting* Ohh, bro..."

    # OS script8:9530
    "You’ve got me all kinds of messed up with how great you look, Annie...":
        "You’ve got me all kinds of messed up with how great you look, sis..."

    # OS script8:9540
    #"Oh, trust me, you've seen nothing yet, my love...":
    #    "Oh, trust me, you've seen nothing yet, sis...",

    # OS script8:9543
    "I-I can't handle this unbearable teasing anymore, Annie...":
        "I-I can't handle this unbearable teasing anymore, sis..."

    # OS script8:9559 {specific}
    # Excludes other lines (d)(x)(no)(l)
    # Bonus Mod
    # Multi Mod
    "Oh babe...":
        "Oh sis..." at script8:9559 or script8:9690 or script8:9588

    # OS script8:9583 {inject} WIP
    #"*Moans* I can feel it...":[
    #    ("*Moans* I can feel it...","script8:9583",[
    #        'a "*Giggles* We’re finally connected..."'
    #    ]),
    #],

    # OS script8:9591
    "You're doing great, babe...":
        "You're doing great, sis..."

    # OS script8:9614
    "Oh babe, y-you feel so good...":
        "Oh Annie, y-you feel so good..."

    # OS script8:9636
    # Overwritten by AS script2:3865, okay
    # "Oh Annie..." -> "Oh sis..."

    # OS script8:9639
    "*Panting* I-I'm cumming, [mc]...":
        "*Panting* I-I'm cumming, bro..."

    # OS script8:9696
    "Not really, but that's not an exact science. You know that.":
        "Not really, but that's not an exact science. Plus we’re siblings, so we especially can’t be taking risks."

    # OS script8:9872
    "You thrust deeply into Annie once more, letting yourself be engulfed by her warmth as your hands explore her, memorizing every ridge and curve of her body.":
        "You thrust deeply into your sister once more, letting yourself be engulfed by her warmth as your hands explore her, memorizing every ridge and curve of her body."

    # OS script8:9944
    "My perfect, beautiful, innocent little Miss Winters...":
        "My perfect, beautiful, innocent little twin sister..."

    # OS script8:9964
    "*Panting* F-Fuck, me too, babe...":
        "*Panting* F-Fuck, me too, sis..."

    # OS script8:9974
    #"*Panting* I WANT... YOUR... S-S-SEED INSIDE OF ME...":
    #    "*Panting* I WANT... MY BROTHER'S... S-S-SEED INSIDE OF ME...",

    # OS script8:9999
    "T-That was... almost a religious experience, Annie.":
        "T-That was... almost a religious experience, sis."

    # OS script8:10057
    "You came over and helped me study, even though you missed a football game with some other kids from school because of it.":
        "You stayed home and helped me study, even though you missed a football game with some other kids from school because of it."

    # OS script8:10069
    "B-But I've liked you since the day I met you!":
        "B-But I've always liked you!"

    # -----------------------------------------

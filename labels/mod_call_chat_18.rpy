################################################################################
# Eternum-IC  ·  labels/mod_call_chat_18.rpy
# Replaces a game label; registered in maps/<group>/labels.rpy.
# Keep Bonus Mod and Multi-Mod tags ([gr], {color=[walk_points]}, ...):
# they are stripped automatically when that mod is not installed.
################################################################################

# Used in full incest and only sister maps, replaces meeting Annie flashback
# BA/N: modified to trigger more reliably, seems to work?  revert if it breaks anything else
    # has two call spots (mod_call_chat_18 and menurestaurant_mod) for the sake of redundancy
label mod_call_chat_18:
    mct "I know that underpass, it always floods." with dis08
    mct "If I hadn't come from Chang's, I'd be stuck there too."
    show gh 8
    mct "Welp, looks like I’ve got a few minutes to myself until Annie shows up."with dis08
    mct "Maybe I could start asking for the..."
    show gh 9
    mct "Hey... it's Raul and Noah!" 
    mct "I love how I keep running into people I know in this town."
    mct "I don't recognize their friend, though."
    stop music3 fadeout 12
    play music2 mafia fadein 10 volume 0.7
    show gh 10 with Dissolve(3.6)
    giu "Ah, Raul... you’ve got a knack for picking out just the right wine. This one’s got the same rich notes as the vintage back in Palermo." with dis17
    rau "We brought it straight from Bosnia, just for you, old friend." 
    show gh 12
    giu "However... as much as I’m savoring this, I’m here to talk business."with dis17
    show gh 11
    rau "What’s on your mind?"
    rau "Anything specific you need to discuss with me and my brother?"
    show gh 12
    giu "Don’t play the fool with me, Raul. It doesn’t suit you."
    giu "We both know why I'm here."
    giu "I’ve come to deliver one final warning."
    giu "Consider it... a gesture of respect. For all the history between our families."
    show gh 14
    rau "A last warning, he says, brother."
    show gh 15
    rau "Do you have any idea what he’s referring to?"
    rau "No, right?"
    rau "Hmm, you'll have to be more specific."
    show gh 13
    giu ". . ."
    show gh 12
    giu "For over 20 years, the seven big families have maintained a delicate balance."with dis
    giu "El Lobo Mendoza rules over South America, Hugo controls Mexico, Ivanov holds sway in Russia, Hiromi in Asia, Callahan on the East Coast..."
    giu "And finally... you’ve got the West Coast... and I got Europe AND Eternum."
    giu "It’s {i}always{/i} been this way."
    show gh 11
    rau "It started being {i}this way{/i} when Eternum was released and you assumed control of it during an extraordinary meeting where only four of the big families were present."
    show gh 12
    giu "*Sighs* It's simple, really."
    giu "Stay out of Eternum, and we won't have any issues."
    show gh 11
    rau "We never questioned your illegitimate grip on this new market, not for a second."
    rau "But let me remind you, my friend, Eternum is vast. I'm pretty sure it's big enough for the both of us."
    show gh 13
    giu "Hmph."
    show gh 12
    giu "So... is this how it's going to be?"with dis
    giu "You want to start a war? Do you really think you stand a chance with Mendoza and Callahan on my side?"
    show gh 11
    rau "We'd never start a war without provocation."
    rau "That's not how we do business."
    show gh 16
    noa "Please, let's eat first and take a moment to cool down."with dis
    noa "It'd be a shame to let the food go cold."
    show gh 12
    giu "Yeah..."
    giu "You'd be wise to listen to your brother, amico mio."
    giu "Maybe you should have heeded his advice a long time ago..."
    show gh 11
    rau "You might be right about that, old friend."
    rau "You just might be right..."
    play sound risingshort5b
    show gh13 with dis22
    pause 1.5
    show gh11b with dis22
    pause 1.5
    stop music2
    play music3 jazzbar
    stop sound
    scene gh 17
    mct "The fuck is going on over there...?"
    mct "They look tense as hell."
    eul "Hi, handsome."
    show gh 18
    mc "Hmm?" with dis
    mc "Oh, hi there."
    show gh 19
    eul "Can I get you started with a drink while you check out the menu?"
    show gh 18
    mc "Uuh... sure!"
    mc "It almost feels weird being offered alcohol at a restaurant."
    mc "I'm still getting used to this whole “legal adult” thing."
    show gh 19
    eul "Gotta thank former President Stabb for the lowered drinking age."
    show gh 18
    mc "*Chuckles* Yeah, I should probably send him a thank-you card."
    show gh 19
    eul "Can I recommend the Grand Rouge from 2008?"
    show gh 18
    mc "Depends. Will it cost me more than my student loans?"
    show gh 19
    eul "*Giggles* It's actually discounted today. It’s our cheapest wine on the menu, but also one of the best."
    show gh 18
    mc "Well, that's a hard offer to refuse, then."
    show gh 19
    eul "Excellent choice! Would you like to look at the menu too?"
    show gh 18
    mc "I checked it out online, actually. We’re going to have one of those five-course menus, but please don’t start serving until my date arrives."
    show gh 19
    eul "Of course."
    eul "If you need {i}anything{/i} to make your wait shorter, please just let me know."
    show gh 18
    mc "I will, thank you!"
    show gh 20 with dis17
    mct "Damn, service here is top-notch." with dis
    mct "We'll have to leave a good tip, I suppose. I'm still not fully used to how the tipping system works in the US either..."
    play sound vibration
    play sound2 vibration
    bla "{sc=1}Your phone buzzes.{/sc}"
    mct "Oh wow, more messages."
    mct "Feeling popular today."
    menu menurestaurant_mod:
        with dis
        "{color=[walk_points]}[gr]Chang" if changaskmicaelaout and chacha1:
            $ chacha1 = False
            call chat(chang_chat2) from mod_call_chat_19
            if changborrowjoke:
                $ changmicaela += 1
                mc "*Snorts* (I swear, if Chang doesn't end up with Micaela I'm gonna be even more heartbroken than him.)" with dis08
            else:
                mct "I really want them to end up together, but... bro, there are limits." with dis08
                mct "That joke is way too good."
            jump menurestaurant_mod
        "{color=[walk_points]}[gr]Alex" if alexpath and chacha2:
            $ chacha2 = False
            call chat(alex_chat4) from mod_call_chat_20
            mct "Damn, Alex has really been pushing herself lately."with dis08
            mct "Since William Bardot basically made her an outcast, she’s been juggling studying, working, and keeping up with her swimming lessons."
            mct "And all on minimum wage."
            mct "If she weren’t so stubborn and let us help her..."
            mct "I’ve got to figure out how to help her without her realizing I’m actually helping her."
            jump menurestaurant_mod
        "{color=[walk_points]}[gr]Nova" if novapath and ((not chacha1 or not changaskmicaelaout) and (not chacha2 or not alexpath)):
            call chat(nova_chat4) from mod_call_chat_21
            if photonovatan:
                mct "Holy smokes, Nova's butt is severely underrated." with dis08
                scene gh 21 
                mct "I have to see those tan lines from the front before they disappear." with dis14
                mct "I wonder how–"
            else:
                mct "Huh, I didn’t even think about that. Entering Eternum without the implant also means all physical impacts carry over to the real world."with dis08
                mct "Interesting."
        "Put your phone away":
            if changaskmicaelaout or alexpath:
                mct "Mmmh, well, I can also reply later." with dis08
                mct "I'll just scroll through Insta and X for a bit."
            else:
                mct "Oh... it was just spam as usual..."
                mct "Well, I guess I'll just scroll through Insta and X for a bit."
            show gh 21
            mct "Heh, I love this new trending meme." with dis14
            mct "It's me for real."
    eul "*Clears throat* Ahem."
    if photonovatan:
        play sound2 whoosh3b
        play soundlow slam3
        play sound plate
        scene gh22
        mc "AAAH!!!{w=0.17}{nw}"
        mc "NO!{w=0.17}{nw}"
        mc "WHA-{w=0.17}{nw}"
        mc "EH-?{w=0.17}{nw}"
        mc "NOT!!{w=0.17}{nw}"
        mc "NOTWHATITSEEMS!"
        scene gh 23
        mc "*Turning around* I wasn't..." with dis12
        mc "I wasn't looking at naked pictures on my phone."
        mc "I was..."
        mc "Please don’t kick me out of the restaurant."
        show gh 34
        eul "*Giggles* Don't worry, sweetheart, I won't tell the manager."
        show gh 23
        mc "I appreciate it."
    else:
        scene gh 23
        mc "*Turning around* Hmm?" with dis12
        mc "Ah, hello again!"
        mc "Is that for me?"
    show gh 34
    eul "I just brought you a little starter. Cream canapes with truffle and cucumber."
    eul "It's on the house, so don't worry about the cost."
    show gh 23
    mc "Ohh... thank you so much!"
    show gh 34
    eul "I just saw you sitting here all alone and figured you'd be hungry."
    show gh 23
    mc "I'm that easy to read, eh?"
    show gh 34
    eul "The kitchen closes in just over an hour, and my shift ends shortly after."
    eul "If you're still feeling... hungry by then, I could help you out. I know some good, cheap spots nearby."
    show gh 23
    mc "Oh..."
    menu:
        with dis
        "{color=[walk_path]}Flirt [red][mt]{s}(Annie Path){/s}":
            $ eulalieflirt = True
            mc "Well... I'll certainly keep it in mind."with dis
            mc "I hate being hungry."
            show gh 34
            eul "*Chuckles* I can imagine..."
            eul "You know, if you're {i}really{/i} hungry, we could even... order room service."
            eul "I've got a room here at the hotel."
            eul "We could drink some wine, play Eternum..."
            show gh 23
            mc "Sounds like a solid plan..."
            eul "Mm-hm..."
        "{color=[walk_points]}[gr]Reject":
            mc "Thank you, but my date must be about to arrive."with dis
            show gh 34
            eul "Yeah, sure..."
            eul "Well... if she ends up not appearing, or if... you just... change your mind... just give me a call."
            eul "Aight?"
            show gh 23
            mc "Uh... sure, thanks for the offer."
    play sound plateputdown
    show gh 35 with dis17
    bla "Eulalie sets the starter on the table and saunters out, deliberately swaying her hips with each step." with dis12
    show gh 70
    if eulalieflirt:
        mct "Wow, this woman's flirting is... direct." with dis15
        mct "I hope Annie doesn't show up when she's saying something awkward."
    else:
        mct "Okay, this woman's definitely hitting on me." with dis15
        mct "I hope Annie doesn’t show up while she’s saying something awkward and get the wrong idea."
    show gh 36
    mct "Hopefully she'll arrive soon, though. I'm starving." with dis
    mc "Hmm."
    mct "At least this little wait helped me shake off those stupid jitters I had earlier."
    mct "You said it yourself. It's just another meal with Annie, like we've normally had these last 10 years."
    mc ". . ."
    mct "Ten years..."
    mct "Man, time flies by."
    mct "Can't believe it's been that long since everything changed."
    mct "10 years and it still feels like it was yesterday."
    mc "Hmph."
    mct "Ten years..."
    stop music3 fadeout 6
    play soundloop town_ambience fadein 7 volume 0.7
    scene gh 37 with Dissolve(3.7)
    show screen tenyearsago
    mct "I remember it clear as day..." with dis15
    mc "*Snorts* Mmh."
    mct "This city sucks ass. This country sucks ass. This continent sucks ass."
    mct "And these stupid buses are crap."
    mc ". . ."
    kid "NO WAAAAY!"
    play music kidsfb fadein 5
    stop soundloop fadeout 22
    show gh 38
    mc "Hmm...?" with dis08
    show gh 39
    kid "WE HAVE THE SAME SHIRT!"
    kid "Where'd you get yours?!"
    show gh 39b
    mc "Uh... online. Probably from the same place you did."
    show gh 39
    kid "No chance, I have no money! My mom got it for me."
    show gh 39b
    mc "Oh... well, I didn't buy mine either. My mom did."
    mc "She got it for my birthday."
    mc "I just told her where to buy it."
    show gh 39
    kid "Uuuhhh... so you know how to use a computer?!"
    show gh 39b
    mc "Erm... I just told her the website, but... yeah, kinda. I guess so."
    show gh 39
    kid "Whoa, cool..."
    c "I'm Chang Wong, by the way!"
    c "I'm 8 years old! Almost 9!"
    show gh 39b
    mc "Oh."
    mc "I'm... [mc]."
    hide screen tenyearsago
    play sound clotheswhoosh
    show gh 40
    c "*Punching the air* Saitama is the best!" with hpunch 
    c "He can beat bad guys with just one punch!"
    mc "...Yeah."
    c "Do you like anime too?"
    show gh 39b
    mc "Uh... yeah, I do."
    show gh 39
    c "Whoa... you're so cool..."
    c "Do you wanna be friends?"
    mc "Um..."
    play sound2 whoosh3b
    play sound3 chair3
    show gh41
    c "*Jumping over the bench* There aren’t a lot of kids around here ‘cause it’s like a business-y area." with hpunch 
    c "And... the kids at school don’t like me much either."
    c "My dad says it’s ‘cause I’m too annoying. And ‘cause I talk too much. But I think it’s ‘cause I’m too mature for my age. Or... at least that’s what my grandma says. She lives in Guangzhou!"
    scene gh 42
    c "By the way, you shouldn't be here alone, you know that?"
    c "You could be kidnapped! Or killed. Or... kidnapped and then killed!"
    show gh 43
    mc "You're alone too!"
    show gh 44
    mc "And I'm not really alone, my dad's inside this office registering our new address."with dis
    mc "We just moved here."
    show gh 45
    c "*Gasps* Wait, so you're gonna live here?!"with dis 
    c "Are you gonna come to our school?!"
    show gh 46
    mc "I guess so."
    show gh 45
    c "*Gasps* That's SO awesome!"
    c "I live here too! My parents have a hotpot restaurant just around the corner! You should totally come someday! Hey, you wanna come too?"
    show gh 46
    mc "Who are you talking to?"
    show gh 45
    c "The girl!"
    show gh 46
    mc "Which girl?"
    show gh 42
    c "The one behind you?"
    show gh 46
    mc "Wha–"
    show gh 47
    mc ". . ." with dis15
    show gh 47b
    mc "Oh..." with dis12
    mc "Hey, Annie."
    mc "Why aren't you with Dad?"
    a ". . ."
    mc ". . ."
    mc "Annie?"
    show gh 49
    c "*Whispering* Do you know each other?"
    show gh 47b
    mc "Yes, she's my-"
    show gh 48
    a "I'm Annie, [mc]'s twin sister."with dis08
    show gh 47b
    c "*Gasps* She can speak!"
    show gh 48
    a "I'm just... shy."
    a "I heard you talking earlier."
    show gh 47b
    a "..."
    mc "This is Chang, Annie."
    show gh 48
    a "Hi Chang."
    a "W-We just moved here..."
    a "Did [mc] already tell you?"
    show gh 47b
    mc "Yep! I did."
    show gh 48
    a "Okay."
    show gh 56
    c "Nice to meet you, Annie!"
    c "Do you want to be my friend, too?"
    show gh 48
    a "S-Sure Chang."
    a "I would like to be your friend."
    show gh 56
    c "Yay! Now we're all friends!"
    show gh 52
    a "B-But I still like [mc] more than you."
    show gh 58
    c "Oh... Ok."
    show gh 52
    a "B-But I like your... s-shirt, Chang."
    show gh 56
    c "OHHH, YOU LIKE ANIME TOO?!"
    show gh 52
    a "Y-Yeah."
    a "I like Sailor Moon."
    show gh 53
    mc "She wanted to be Sailor Moon for Halloween."
    show gh 56
    c "Cool! Do you wanna play with us?! Let's meet at school tomorrow at lunch and pretend to be something we all know!"
    c "How about... Spider-man?!"
    show gh 52
    a "I don't know that one."
    show gh 54
    a "But I like Minions! And Frozen!"with dis08
    show gh 49
    c "Uh... I haven't seen that."
    c "How about... Harry Potter?"
    show gh 48
    a "Haven't seen it yet."
    show gh 49
    c "SpongeBob?"
    show gh 48
    a "No."
    show gh 49
    c "Adventure Time? Pokemon? Transformers?"
    show gh 48
    a "Sorry."
    show gh 49
    c "Eh... Star Wars?"
    show gh 48
    a "I haven't–"
    show gh 54
    a "Wait... yes! We saw it!" with dis06
    a "They were super old movies!"
    show gh 56
    c "Oh, NICE! Let's play that!"
    play sound pop
    play sound2 whoosh6
    show gh 57
    mc "I wanna be Luke!"with pl
    play sound pop
    play sound2 whoosh6
    show gh 54
    a "I wanna be Vader!"with pl
    play sound pop
    play sound2 whoosh6
    show gh 56
    c "I wanna be–" with pr 
    show gh 58
    c "Wait, what? No! I wanna be Vader!"with dis06
    c "You have to be Princess Leia!"
    show gh 59
    a "I don't wanna be Leia, she was so boring."
    a "I wanna be Vader and make everyone go “whoa, she's so strong!”"
    show gh 58
    c "Agh... okay, I'll be Leia."
    show gh 54
    a "Thanks!"
    show gh 60
    c "Alright, so here's the game!"
    c "I have some sticks we can use as lightsabers."
    c "I can put them in my bag and–"
    play sound whoosh6
    play sound2 slam3
    play sound3 leather
    show gh61
    cmom "{sc=2}{size=40}{font=chinafont.ttf}王常！ 你个小兔崽子，说了让你赶紧买完菜回饭店！！！{/sc}"with vpunch 
    cmom "{sc=2}{size=40}{font=chinafont.ttf}你在这坐着干嘛？！{/sc}"with hpunch
    scene gh 62
    c "{sc=2}{size=40}{font=chinafont.ttf}我马上就去！ 我正跟我的朋友说再见呢！！！！{/sc}" with hpunch 
    play sound rubbody
    show gh 63 with dis12
    c "Sorry friends, I gotta go back with my mom now!" with dis12
    c "I'll continue later!"
    show gh 64
    cmom "Yeah, sorry, guys, but Chang’s gotta head out."
    cmom "You can hang out with him all you want after school..."
    show gh 65
    cmom "...as long as he finishes his homework first."
    show gh 63
    c "I'll have them done tomorrow! Promised!"
    c "Don't miss me too much!"
    show gh 54
    a "Guess we still have to wait for Dad..." with dis2
    a "Do you really think we'll see Chang again?"
    show gh 55
    mc "Yeah, he said he's going to our school."
    show gh 54
    a "You really think so...?"
    show gh 55
    mc "Yeah... is something wrong?"
    show gh 48
    a "I don’t want people to disappear again... like with Mom, and Dalia, and Penny..."
    show gh 55
    mc "Awh... don’t worry, you’ll always have me!"
    show gh 66
    a "Then pinky promise!" with dis
    mc "What...? What for?"
    a "Promise you'll never leave me!"
    show gh 67
    mc "Yeah, sure. Pinky promise." with dis
    mc "I'll always be by your side, sis."
    a "Forever!"
    show gh 54
    a "Okay!" with dis12
    a "I'll go see if Dad is done yet!"
    a "Wait here!"
    show gh 55
    mc "I won't go anywhere!"
    show gh 38
    mc ". . ." with dis2
    mct "We made a friend already... and Annie's starting to smile again..."
    mc ". . ."
    play soundlow wood2 volume 0.5
    show gh 68 
    mc "*Swinging your legs* (Maybe it won't suck ass so much after all.)" with dis15
    $ renpy.music.set_volume(0.15, channel='music3')
    stop music fadeout 8
    play music3 jazzbar fadein 6
    scene gh 69 with Dissolve(3.4)
    mc "*Chuckles* Hmm." with dis2
    mct "The day after, we spent the entire afternoon playing together."
    mct "Sometimes, it feels like we're still those kids deep down."
    play sound annierunrest
    stop music3 fadeout 2
    show gh 70
    wai "Hey, hey!" with dis 
    wai "Excuse me, miss, do you have a reservation??" 
    play music2 annielove fadein 4
    show annierestaurant with dis2
    pause 2
    a "{bt=2}*Panting* Aaahh... ahh... aahh... ahh...{w=7.3}{nw}{/bt}" with dis3
    $ unlock_look("annie", 13)
    play soundlow rubbody
    scene gh 71
    a "*Panting* I..." with dis14
    a "*Panting* I-I'm so sorry!"
    a "*Panting* I ran as f-fast as I could, I swear!"
    show gh 72
    mc "But we're definitely not those kids anymore..."
    mc "Wow..."
    show gh 73
    a "What...?"with dis06
    show gh 74
    mc "*Chuckles* Nothing."
    mc "Just thinking."
    show gh 71
    a "I-It's not my fault!" with dis06
    a "That stupid bus took a ridiculous detour, so I decided to walk, b-but I couldn't move fast with these heels, and I was so scared I’d trip and get my hair all messed up, and–"
    show gh 72
    mc "Hey, hey! I haven't even been here that long!"
    mc "No problemo!"
    show gh 71
    a "You sure...?"
    a "But the kitchen closes in just one hour!"
    show gh 72
    mc "Then we'll just have to eat faster!"
    mc "You're here now... and you look absolutely stunning. That's all that matters."
    mc "You've never been more beautiful, Annie."
    show gh 75
    a "Oh... r-really? Do you like the dress?" with dis15
    a "It's... it's new!"
    a "I bought it yesterday."
    a "Along with the shoes, the necklace, and... a new perfume."
    show gh 76
    mc "Everything's perfect."
    mc "All of you."
    show gh 75
    a "Phew... thank goodness."
    a "I was afraid the rain would mess something up."
    a "Or that... I'd be too late and you'd have left already."
    show gh 76
    mc "*Chuckles* As if I could do that. I'd wait all night for you if I had to."
    mc "I’d even ask you to stay standing all night just so I could keep admiring you, but I bet you’re tired."
    mc "Good thing I saved you the best seat in the restaurant!"
    mc "*Pointing at the seat in front of you* M'lady, please..."
    play sound clothes3
    play soundlow ["<silence 1.3>", chair3] volume 0.6
    show gh 77
    bla "Annie sits in front of you with a radiant smile. Her new perfume wafts through the air, captivating your senses." with dis15
    show gh 79
    a "Whew... I was also worried I might be overdressed, but thankfully, there are other women in dresses too."
    show gh 77
    mc "If anything, I’m the one underdressed tonight... sorry about that."
    mc "Next time, I'm gonna show up in a suit, I swear."
    show gh 78
    a "Nah, you look great."
    a "Honestly, you look... perfect."
    show gh 77
    mc "Even the hair?"
    show gh 78
    a "*Giggles* Of course! That messy fringe is just so you."
    show gh 77
    mc "*Chuckles* Thank you for the reassurance."
    mc "And speaking of hair, what did you do to yours?!"
    mc "I knew you were growing it out, but wow!"
    show gh 80
    a "Oh... I didn't do anything too fancy, really." with dis12
    a "I just teased the roots a bit and used a lot of hairspray to... you know, add some volume."
    show gh 81

    # CCMOD: PHONE
    if renpy.loadable("achievements/achievements.rpy"):
        $ unlock_wallpaper_by_name("wp_annie_14")

    mc "You're gonna have to give me the brand of that hairspray."
    show gh 80
    a "Sure thing! It's one Penelope recommended me."
    show gh 81
    mc "*Chuckles* Ah, of course, who else but our personal stylist."
    play soundlow clothes3
    play sound clothes3
    show gh 82
    a "So... tell me, what did you do while you were waiting for me here?" with dis14
    a "*Giggles* Besides, you know, drowning in sadness and yearning, of course."
    show gh 83
    mc "Well, I had some wine, replied to a few messages, and just checked out the place."
    mc "Raul and Noah are here too! But they’re with someone I don’t know, so I figured it’d be best not to interrupt."
    show gh 84
    a "Uhh... you were busy, busy!"
    a "Looks like you don't need me to keep you entertained."
    show gh 85
    mc "Actually, just before you got here, I was reminiscing about the day we arrived in Europe and met Chang."
    show gh 82
    a "Ohh... I'm surprised you still remember that."
    show gh 83
    mc "By all means! When we moved to London, everything felt like it was falling apart. But Chang helped turn that around, and the two of us grew closer than ever."
    mc "I remember every detail of that day."
    show gh 84
    a "Every detail, huh...? Let me check that!"
    a "What was I wearing?"
    show gh 85
    menu:
        with dis
        "Denim overalls over a rainbow-striped t-shirt":
            mc "Denim overalls over a rainbow-striped t-shirt." with dis06
        "A pink hoodie paired with leggings":
            mc "A pink hoodie paired with leggings." with dis06
        "{color=[walk_points]}[gr]An orange shirt tucked into a skirt with suspenders":
            mc "An orange shirt tucked into a skirt with suspenders." with dis06    
            show gh 84
            a "And what were we waiting for?"
            show gh 85
            menu:
                with dis
                "For Chang's hotpot restaurant to open":
                    mc "For Chang's hotpot restaurant to open." with dis06
                "{color=[walk_points]}For Dad to finish the registration [annie_pts]":
                    mc "For Dad to finish the registration." with dis06
                    mc "You bugged him over and over until he was done."
                    $ annie_points += 1
                    play sound beat
                    show screen heartbeat
                    show gh 82
                    a "Wooooooow... impressive memory!"with dis
                    show gh 83
                    mc "Naturally."
                    mc "Unlike you, I’ve got a special place in my mind where I treasure every second I spend with you."
                    show gh 84
                    a "What do you mean, “unlike me”?!"  
                    jump rememberdinnersuccess                
                "For a bus to go see pandas at the zoo":
                    mc "For a bus to go see pandas at the zoo." with dis06
    show gh 84
    a "Wrong!"
    a "SO wrong! *Chuckles* You said that so confidently that you almost made me doubt myself!"
    
    # CCMOD: ACHIEVEMENT: "You Know You Can Rollback?"
    if renpy.loadable("achievements/achievements.rpy"):
        $ award_by_name("You Know You Can Rollback?")
    
    show gh 85
    mc "*Chuckles* In my defense, it was so long ago that no one would remember the details."
    show gh 84
    jump rememberdinnersuccess

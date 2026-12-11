################################################################################
# Eternum-IC  ·  labels/daliacove_mod.rpy
# Replaces a game label; registered in maps/<group>/labels.rpy.
# Keep Bonus Mod and Multi-Mod tags ([gr], {color=[walk_points]}, ...):
# they are stripped automatically when that mod is not installed.
################################################################################

# Used in base map, adds a few flavor lines
label daliacove_mod:
    stop music fadeout 6
    show black with Dissolve(2.2)
    pause
    show screen afewhourslater with dis17
    pause
    if tellpassword:
        play music2 party fadein 7
        hide screen afewhourslater
        scene cd 1
        with Dissolve(2.2)
        pause
        gymm "Blake! Beer me, dude!"with dis08
        gymm2 "Here you go! Cold and bubbly!"
        gymm "Thanks, bro."
        mc "Holy shit!"
        show cd 0
        mc "(Look at this!)" with dis12
        mc "(I wasn't expecting a whole beach party here! I guess that’s one way for Dalia to get over the competition.)"
        mc "(From what she told me, I assumed it was gonna be a quiet cove.)"
        mc "(There's a pretty good vibe here, though.)"
        show cd 0b
        mc "Well, well, well..."with dis12
        mc "What do we have here?"
        mc "You forgot to tell me that you threw parties in your \"private\" server, didn't you?"
        d ". . ."
        mc "Hello? Earth to Dalia."
        show cd 0c
        d ". . ." with dissolve
        mc "Hey, I won't complain, though. It's a really nice setup you have here."
        mc "Who are all these people, though? Friends from...?"
        d ". . ."
        mc "Cat got your tongue or what?"
        bro "Welcome to the party!"
        show cd 0f
        mc "*Turning around* Huh?"with dis
        mc "What? What the fuck are you doing here? Did you seriously invite him too?"
        show cd 0g
        bro "I'm the one who's throwing the party."
        bro "But don't worry, I'll let you stay."
        if punchbrock:
            show cd 0h
            bro "That fucking punch of yours still hurts even in Eternum, not gonna lie..." with dis
            show cd 0g
            bro "But no worries bro, I don't hold grudges. It was just a lucky hit, anyway..." with dis
        show cd 0f
        mc "What are you talking about? Do you know the password too?"
        show cd 0g
        bro "Of course I do. You told me yourself."
        show cd 0f
        mc "What? No, I didn't."
        show cd 0g
        bro "Of course you did. Don't you remember? In the fitness room, with that friend of yours with that shirt of Micaela."
        show cd 0f
        mc "What?! You were eavesdropping on us?! You're a fucking asshole!"
        mc "That was private!"
        show cd 0g
        bro "It's not as if you were whispering, bro."
        bro "Having a private server in Eternum and not sharing it is a very selfish thing, after all. I thought you were inviting everyone in the gym to come."
        bro "Now it's so much more fun!"
        show cd 0f
        mc "(Fucking idiot...)"
        show cd 0c
        mc "*Turning around* O-Okay, I can explain."with dis
        bro "Yo guys, let's turn up that music! I want all of Eternum to hear us!"with hpunch
        mc "I didn't tell him, I swear!"
        mc "But he was spying on me when..."
        show cd 0d
        d ". . ." with dis12
        d "Don't talk to me ever again."

        # CCMOD: ACHIEVEMENT: Oathbreaker
        if renpy.loadable("achievements/achievements.rpy"):
            $ award_by_name("Oathbreaker")

        mc "W-What?"
        show cd 0e with dis
        mc "Dalia!" with dis08
        mc "Oh... FUCK!"
        mc "(I really screwed the pooch this time...)"
        show cd 1
        mc "*Sighs* (I guess I'll just log off for today...)"with dis15
        mc "(She seemed really upset...)"
        mc "(And to be fair, she has reasons to be.)"
        mc "(Anyway... I'll apologize after she cools off. This is just the bathtub thing all over again.)"
        mc "(Tomorrow's another day...)"
        $ daliapath = False
        $ daliau = False

        # CCMOD: ACHIEVEMENT: Jerry's Big Chance
        if renpy.loadable("achievements/achievements.rpy"):
            $ award_by_name("Jerry's Big Chance")

        jump nightmare04
    play musicb waves2 fadein 7
    hide screen afewhourslater
    scene cd 1
    with Dissolve(2.5)
    pause
    show cd 2 with dis2
    pause
    d ". . ."with dis08
    show cd 3
    d "(Today the sea is very calm.)"with dis15
    d "(I wish it was always like this... It almost looks like a pool.)"
    d ". . ."
    d "*Sighs*"
    d "(I'm pathetic.)"
    show cd 4 with dis17
    pause
    play sound sand
    stop musicb fadeout 15
    play music2 cove fadein 5
    show cd 5 with dis15
    pause .2
    mc "Did you know that sex is a death sentence for octopuses?" with dis
    mc "After the mating is done, it's game over for both of them."
    show cd 6
    mc "The male wanders off to die, and the female guards their eggs so obsessively that she even stops eating."with dis
    mc "When the eggs hatch, her body undergoes a cascade of cellular suicide until she dies as well."
    mc "Quite a sad fate, huh? Nature sure can be cruel."
    d ". . ."
    show cd 8
    d "How did you know where I would be?"with dis08
    show cd 7
    mc "Well, you told me yourself that you liked to come here when you wanted to relax or be alone."
    mc "I assumed I'd find you here."
    show cd 8
    d "When I told you the password, you said that you wouldn't come here without asking for my permission first."
    show cd 7
    mc "That’s true. Guilty as charged!"
    mc "I just thought that... after what happened, you'd like to have some company."
    show cd 8
    d "I don't wanna talk about it."
    show cd 7
    mc "No one's forcing you to!"
    mc "I was just telling you some awesome trivia about the fascinating world of octopuses. Technically, it was you who interrupted me and my fun facts."
    show cd 9
    d "*Snorts*" with dis04
    show cd 10
    d "True. I'm sorry."
    d "Please continue. Enlighten me."
    show cd 9
    mc "Thank you."
    mc "You see... although it's commonly said that they have 8 legs, in fact they have 6 arms and 2 legs."
    mc "If they are desperately hungry, they can eat their own arms, which will grow again after some time."
    mc "They have 3 hearts, and their blood is blue!"
    show cd 10
    d "Oh, so they're true blue royalty, huh?"
    show cd 9
    mc "Exactly!"
    mc "Not to mention, they're also said to be the most intelligent animal of all invertebrates."
    mc "They say that if octopuses had longer life spans, they would be the dominant species in the world."
    show cd 10
    d "Wow, that's scary."
    show cd 9
    mc "Right? We'd better be on the watch. You never know when they could attack... Plus, you ever see all that tentacle porn online? That shit’s not something to mess around with."
    show cd 10
    d "*Laughs* How the hell do you know all this stuff?"
    show cd 9
    mc "I've always liked the sea and marine life."
    mc "Do you remember when we went to the Aquarium?"
    mc "When we were like... 7?"
    show cd 10
    d "I do!"
    d "Mom took us there for my birthday."
    if divinationflashback:
        d "I remember seeing the sharks and thinking..."
        show cd 6
        mc "\"{i}One day I'll have my own boat! {/i}\""with dis12
        mc "\"{i}I'll navigate the seven seas and discover all the sea monsters that are hiding across the world! {/i}\""
        mc "\"{i}I'm Dalia the Explorer! {/i}\""
        show cd 11
        d "H-How do you remember that?" with dis12
        d "I thought you said you barely remembered your time in Kredon..."
        show cd 12
        mc "I was playing with Penny and Luna the other day and we used a device that dug up some old memories."
        mc "*Chuckles* And it's hard to forget your \"Dalia the Explorer\" phase."
    else:
        d "I remember seeing the sharks and thinking that one day I'd explore the seven seas with my own boat."
        show cd 9
        mc "I do remember your \"Dalia the Explorer\" phase!"
    mc "You kept repeating it all the time."
    show cd 10
    d "*Sighs* Yeah..." with dis04
    d "That was fun."
    d "I miss those carefree days when my only concern was what Mom would give us for dinner."
    show cd 9
    mc "*Chuckles* If it had been up to me, I'd have only eaten candy and potato chips all day."
    mc "Good thing that’s changed."
    show cd 10
    d "Yeah..."
    show cd 14
    d "Look, [mc]..." with dis12
    d "I appreciate you coming here. I really do."
    d "But... you can go now, don't worry about me."
    d "I mean, I know what you're thinking."
    d "\"This drama queen’s overreacting to a stupid competition that has 0 real-world value.\""
    d "\"If she'd had any {i}real{/i} problems during her lifetime, she wouldn't be crying over something so trivial.\""
    d "\"What a spoiled little girl.\""
    show cd 15
    mc "Wow, everything you just said was wrong."with dis12
    mc "I wasn't thinking that at all. I thought you knew me better than that, Dalia."
    mc "That competition was important to you, and that's all that matters."
    mc "I've been hearing you waking up at 5 AM every morning to go train."
    mc "I've seen your folders full of different gym programs."
    mc "I've even seen your sneakers’ soles get completely worn down and reduced to shreds from overuse."
    mc "No one likes to lose. After so much effort, I'd be pissed too."
    mc "It's totally normal."
    show cd 14
    d "It's..." with dis
    d "It's not even about the damn competition."
    d "It's just that... being good at sports is the one thing I have."
    d "I'm not funny. I'm not particularly clever or cunning, like Mom. I don’t have Penny’s supermodel-tier looks. I don't have any talent for music or art... I'm average at everything."
    d "The one thing I had was being... \"the fit girl.\""
    d "And if I can't even get that right..."
    d "Then I'm nothing."
    show cd 13
    mc "(Damn, I didn't know Dalia was so insecure deep down.)"
    mc "(It hurts to see her like this.)"
    show cd 15
    mc "You're unique and special, Dalia. You don't have to be the best at something to be somebody."with dis
    mc "Look at me! I'm the most average dude you'll ever see! I don't have any real talent, and yet, here I am."
    show cd 14
    d "That's not true."with dis
    d "You're a lot smarter than me. You got offered a full scholarship to participate in Kredon’s student exchange program."
    d "You started playing Eternum a few weeks ago, and you already managed to surpass me and learn a secret magic no one knows anything about."
    d "You're special..."
    play sound sand
    show cd 16
    d "And I'm not." with dis12
    d "Let’s just stop arguing about it and accept it."
    d "Acknowledging and accepting it are the first steps t–"
    play sound snow2
    show cd 17
    mc "*Getting on top of her* Okay, that's enough!"with dis08
    d "W-What are you doing?!"
    show cd 18
    mc "You're done talking nonsense for today."with dis
    mc "You're amazing, Dalia. Everything about you is amazing. And we're not leaving this beach until you accept it."
    show cd 19
    d "Okay, okay..."with dis04
    show cd 18
    mc "No, not okay. I want you to say it out loud."with dis04
    mc "\"I'm amazing.\""
    show cd 19
    d "Oh come on, what are we, 5?"with dis04
    d "Don't make me do it."
    show cd 18
    mc "I don't know about you, but I can stay here all day. This pose is quite comfortable."with dis04
    show cd 19
    d "You're kinda crushing my stomach."with dis04
    show cd 18
    mc "More reason to do what I say, then."with dis04
    show cd 19
    d "*Sighs* What the hell do you want?"with dis04
    show cd 18
    mc "\"I'm amazing.\""with dis04
    show cd 19
    d "*Sighs*"with dis08
    d "{size=25}I'm amazing..."
    show cd 18
    mc "Yes, you are."with dis08
    mc "You're funny, you're generous and kind, and you're the strongest girl I know."
    mc "You're one of my favorite people to spend time with, and one of the sexiest women I've ever met."
    mc "Your face looks beautiful at any time of the day, and you have an absolutely killer body."
    mc "Oh..."
    mc "And you're a pretty good kisser too."
    play sound snow2
    show cd 20
    d "*Snorts* Shut up! Haha!"with dis
    d "Don't remind me of that!"
    show cd 22

    # CCMOD: PHONE
    if renpy.loadable("achievements/achievements.rpy"):
        $ unlock_wallpaper_by_name("wp_dalia_4")

    mc "*Chuckles* Hey, it's true!" with dis15
    show cd 21
    d "*Chuckles* That was so embarrassing! I don't know what got into me. God, did you see the looks on their faces?"
    d "I wish the ground swallowed me up at that moment!"
    show cd 22
    mc "Hey, I actually thought..."
    mc "It was a good kiss."
    show cd 21
    d "Yeah, I guess it was..."
    show cd 24
    d "Thank you [mc]."with dis12
    show cd 23
    mc "For what?"with dis04
    show cd 24
    d "Talking to you made me feel better."with dis04
    d "It always does..."
    d "I guess you can add that to the list of your many talents."
    show cd 23
    mc "I have far too many talents. I’m gonna have to start carrying a list around."with dis04
    show cd 24
    d "*Chuckles* Oh, really?! Now you're showing your true colors!"with dis04
    d "Your humbleness from before was all a facade, wasn't it? “I’m the most average dude you’ll ever see.” You liar!"
    show cd 23
    mc "Oh yeah, totally. Now that you’ve accepted that you're amazing too, I don't have to pretend anymore."with dis04
    mc "I'm pretty damn awesome, let's be honest."
    show cd 24
    d "*Laughs* Fuck off."with dis04
    show cd 23
    mc "*Laughs*"with dis04
    show cd 1 with dis2
    stop music2 fadeout 9
    play music waves2 fadein 10
    d "Well, I guess we should get going now." with dissolve
    d "I think it's pretty late."
    if punchbrock and daliabet:
        mc "Oh, before we leave, I wanted to ask you something..."
    else:
        mc "Yeah, I guess it is."
        mc "I'm really hungry."
        d "I hope you are, because I'm making dinner tonight. And I'm serving Dalia-sized portions!"
        mc "Nice!"
        $ daliapath = False
        $ daliau = False

        # CCMOD: ACHIEVEMENT: Jerry's Big Chance
        if renpy.loadable("achievements/achievements.rpy"):
            $ award_by_name("Jerry's Big Chance")

        jump nightmare04
    mc "Do you remember our bet in the Semper Invicta server?"
    show cd 27
    d "Oh man, hold your horses bud!" with dis15
    d "Don't you try to take advantage of this situation!"
    d "Thanks to you I'm not feeling down anymore, so you won't be able to have your way with me in a moment of weakness, sorry."
    show cd 26
    mc "Oh I know, that's why I'm bringing it up."
    show cd 28
    d "Look, I'm very tired, and my shorts are full of sand, so I'm not in the mood to fight with you right now."
    d "Maybe... another day."
    show cd 26
    mc "You should get rid of the sand if it’s making you uncomfortable."
    show cd 27
    d "I’m not gonna fight you, [mc]."
    d "Our... \"bet\" will have to wait."
    show cd 26
    mc "I know! I just want to tell you something. Trust me, you're gonna love it."
    show cd 27
    d "Why are you so pushy? You don't have a chance against me anyway."
    show cd 26
    mc "Ahhh, it's nice to see you regaining self-confidence."
    d ". . ."
    show cd 29
    d "What are you concocting in that pervy little brain of yours?" with dis12
    mc "I'm innocent, I swear."
    d "Of course..."
    show cd 30
    d "Fine, fine, let me “get comfortable.”"with Dissolve(1.3)
    d "It was a bad idea to sit down on the sand with pants on, anyway."
    mc "That's exactly what I'm saying."
    play sound clothes3
    show cd 31 with dis15
    $ unlock_look("dalia", 9)
    mc "(Jesus...)" with dissolve
    show cd 32
    mc "This bikini looks good on you, Dalia." with dis
    d "Thanks. I knew I liked it beforehand because I have the exact same model in the real world, so I bought it here as well."
    mc "You’re definitely looking more comfortable now."
    d "Oh, for sure..."
    play sound sand
    show cd 33 with dis15
    mc "(Oh my fucking god, those hips...)"with dissolve
    # ===== new stuff =====
    if nancy03scene:
            mc "(Those abs... is it bad that I want to lick them? Maybe I'm just pent up after happened with Mom...)"
    else:
            mc "(Those abs... is it bad that I want to lick them?)"
    # ===== end new stuff =====
    show cd 34
    d "Okay, so... what did you want to tell me? I'm all ears."
    show cd 33
    mc "Ah, yeah."
    mc "Y’know that asshole from the gym, Brock? The guy you unjustly lost to?"
    d "Mm-hm."
    mc "After you left, we had a little argument, he provoked me, and..."
    mc "I might have punched him in the face."
    mc "Maybe a bit too hard."
    show cd 34
    d "*Snorts* Seriously?"
    show cd 33
    mc "Yeah. I think he fell unconscious."
    show cd 34
    d "Hah! Serves him right. Nice one!"
    show cd 33
    mc "Yeah, the guy was a total idiot."
    show cd 34
    d "Definitely."
    d "But... I fail to see the connection between this and our bet, though."
    show cd 33
    mc "Well, that's the thing... {i}Technically{/i}, you lost against him in combat."
    mc "And {i}technically{/i}, I beat him shortly after."
    mc "Therefore, by the transitive property, I beat you too."
    show cd 34
    d "*Chuckles* Excuse me? That's not how it works at all."
    show cd 33
    mc "I'm pretty sure it's valid. We didn't specify the rules."
    show cd 34
    d "Yeah, we didn't, but it's common sense."
    d "If I had made out with my sister yesterday, does that mean you could say that you’ve kissed Penelope too?"
    show cd 33
    mc "You made out with Penelope yesterday?!"
    show cd 34
    d "*Laughs* Of course not! I'm just trying to show the flaw in your logic."
    show cd 33
    mc "Okay, okay... whatever you say..."
    mc "*Chuckles* It was worth a try, though."
    mc "I was hoping I didn't have to punch that pretty face of yours in order to win, but I guess I'll have to do it. You’ve left me no choice."
    mc "Unless you find another technicality, of course..."
    show cd 34
    d "You're the one who's trying to find loopholes in our bet."
    show cd 33
    mc "*Chuckles* That depends on how you look at it."
    mc "Anyway, let's go home."
    mc "I loved spending some time with you in your server, Dalia. Thanks for letting me visit."
    d ". . ."
    # ===== new stuff =====
    d "{size=15}Fuck it"
    mc "What did you say?"
    show cd 34
    d "I said fuck it... let's do it."
    # ===== end new stuff =====
    show cd 33
    mc "The Exit Portal inside the cave is the only one around? Have you ever explored the rest of the island?"
    show cd 34
    d "I'm talking about the bet. Let's do it."
    show cd 33
    mc "The..."
    $ renpy.music.set_volume(0.4, channel='music3')
    play music3 covesexy fadein 8
    stop music fadeout 10
    mc "W-Wait, what?"
    show cd 34
    d "Isn't that what you wanted?"
    show cd 33
    mc "Um... y-yeah..."
    play sound sand
    show cd 35
    d "*Undoing her bikini* Never let it be said that Dalia doesn't honor her bets." with dis12
    if not rotundafail:
        d "The other day I bet and won 100 eternals in the rotunda from Jasticus' trainer."
    d "Sometimes you win, sometimes you lose..."
    play sound2 sand
    show cd 36
    mc "*Standing up* Did this really work? Or am I dreaming?"with dis12
    show cd 37
    d "Everything you did for me today really meant a lot. Coming to the competition, giving me that pep-talk before the trials, cheering me on and cheering me up..."with dis04
    d "You came looking for me when I was at one of my lowest points, and you helped me regain my self-esteem."
    d "And... well, that kiss honestly wasn’t half bad."
    d "So... as a thank you for everything... I'm choosing not to overthink your definition of \"beating me in a fight.\""
    show cd 38 with dis17
    mc "My god..." with dis08
    mc "You're fucking perfect..."
    show cd 39
    d "You’re saying so many nice things today... but well, I can't say I don't like being praised..."with dis04
    play sound sand
    show cd 40
    if dalianaked:
        d "I know you already saw me naked, but I hope this can still get you in the mood." with dis12
    else:
        d "Well... I hope this is enough to get you in the mood."with dis12
    d "It's gonna be difficult to do my part otherwise."
    show cd 41

    # CCMOD: PHONE
    if renpy.loadable("achievements/achievements.rpy"):
        $ unlock_wallpaper_by_name("wp_lewd_dalia_1")

    mc "I doubt that'll be a problem..."
    if dalianaked:
        show cd 40
        d "At least this time I'm getting naked for you voluntarily, not accidentally. You creep."
        show cd 41
        mc "I thought it was clear that that was just a huge misunderstanding..."
        show cd 40
        d "*Giggles* I still have my doubts..."
    show cd 42 with dis15
    d "*Starts to slowly open your fly*"with dis08
    # ===== new stuff =====
    mc "(Oh... fuck yeah! My sister's gonna give me a blowjob!)"
    if icmod.effective_mode() == "incest":
        if anniethigh and nancy03scene:
            mc "(Screw it! I've already done things with Mom and Annie, so this can't be much worse.)"
        elif anniethigh and not nancy03scene:
            mc "(Screw it! I've already got a thighjob from my twin sister so this can't be much worse.)"
        elif not anniethigh and nancy03scene:
            mc "(Screw it! I almost had sex with Mom, so this can't be any worse.)"
    elif nancy03scene:
        mc "(Screw it! I almost had sex with Mom, so this can't be any worse.)"  
    # ===== end new stuff =====
    play sound zip
    pause .2
    play sound2 clothes3
    show cd 43 with dis17
    d "What the..." with dissolve
    d "Jesus Christ..."
    d "I wasn't expecting..."
    d "T-That..."
    show cd 44
    mc "*Taking off your shorts* I mean..."with dis15
    play sound clothes3
    show cd 45
    mc "You made me so fucking horny, Dalia. Do you see how hard you made me?"with dis12
    mc "I’m like a rock. Couldn't help it. Your tits, your ass, your abs... the entire package."
    show cd 46
    d "Still, that was way too fast. Did you get hard during our sincere and emotional exchange?"with dis04
    show cd 45
    mc "Of course not... only once you took off your pants. Your tummy is way too sexy."with dis04
    show cd 46
    d "I'll choose to believe you..."with dis04
    d "I don't want to dirty our best memory together."
    show cd 45
    mc "Dirty the memory? We're only making it better..."with dis04
    show cd 46
    d "Yeah, I’m sure we’re making it better for you."with dis04
    d "Anyways..."
    d "I should probably start before this... monster starts going down."
    show cd 45
    mc "I don't think that's gonna happen..."with dis04
    mc "Take your time... I’m not in a rush."
    show cd 47
    d "*Gets close to you*" with dis15
    mc "(Oh fuck yeah...)"
    d "(Jesus, this thing looks huge up close... and the smell...)"
    show cd 48
    mc "You sure you can take it?" with dis
    show cd 49
    d "Of course."
    show cd 48
    mc "Is it making you horny?"
    show cd 49
    d "N-no!"
    show cd 48
    mc "You're in denial today, Dalia..."
    show cd 50
    d "I'm already starting to regret agreeing to this."with dissolve
    mc "Your mouth says that, but your eyes say otherwise..."
    d "Shut up, idiot."
    show cd 51
    blank "{i}She starts licking the head of your penis."with dis12
    mc "Oh, yeah..."
    show cd 52
    blank "{i}Gently kisses and licks you along the length of your cock."with dis12
    show cd 51
    mc "(I can feel how her breathing keeps speeding up...)"with dis12
    show cd 52
    mc "You're driving me insane, Dalia..." with dis12
    mc "Stop teasing me... Put it inside your mouth, please..."
    d "I thought you said you weren’t in a rush..."
    show cd 51
    mc "I might have spoken too soon..."with dis12
    show cd 53 with dis12
    mc "Oh, y-yes..." with dissolve
    show cd 51
    d "Does it feel good?" with dis12
    show cd 53
    mc "It feels amazing..." with dis12
    show cd 54
    d "*Slight moan*"with dis12
    mc "Oh fuck yeah, baby..."
    show cd 55
    mc "(Oh my god, Dalia's sucking my cock...)"with dis12
    mc "(This is like a dream come true...)"
    show cd 56
    mc "Oh... fuck, your mouth is so warm..." with dis12
    mc "That’s a good girl..."
    show cd 57
    mc "(God, I'm stretching her little mouth so much...)"with dis
    show cd 56
    mc "That's it, Dalia..."with dis
    mc "Deeper..."
    show cd 57
    mc "Make it wet..."with dis
    show cd 58
    mc "Now, let's try that ability of yours we talked about all those weeks ago, shall we?" with dis12
    d "Mmmm...?"
    play sound blow4
    play sound2 blow4
    show cd 59
    blank "{i}You gently push Dalia's head further onto your cock."with dis12
    d "Mmmph!"
    mc "Oh f-fuck, yes!"
    play sound3 blow5
    show cd 60
    d "*Recovering her breath* AAahh..." with dis12
    mc "Holy shit, so it was true, huh? No gag reflex..."
    d "*Panting* I m-might have underestimated the size..."
    mc "Is it too much for you?"
    d "*Panting* Of course not, but..."
    d "W-Well, I s-still have to breathe, you know?"
    d "Are you trying to kill me?"
    mc "Not at all..."
    mc "I'll let you set the pace... Be as greedy as you want."
    scene cd 56
    d "Hmmmph..." with dis12
    mc "Oh yeah... that's a good girl..."
    $ renpy.music.set_volume(0.1, delay=5.0, channel='music3')
    play music blowjob2 fadein 5
    show daliablow1 with Dissolve(2.5)
    mc "Ohhhh Jesus..."with dis08
    mc "(She's taking it so fucking deep...)"
    mc "(God, I can feel the tip of my cock slipping down her throat...)"
    mc "(And yet, she keeps taking it in and out without a single gag...)"
    d "*Moans*"
    mc "H-Holy shit, Dalia, you're a fucking natural..."
    mc "It’s so tight... almost feels like a pussy..."
    mc "Ahhh..."
    mc "Your throat’s squeezing me so much..."
    mc "Y-You're enjoying this too, aren't you?"
    d "Mmmmhmm..."
    mc "That’s what I thought... You dirty girl..."
    pause
    mc "Come here, I wanna fuck your juicy mouth..."with dissolve
    d "*Moans*"
    mc "That’s it..."
    play music2 blowjob4 fadein 5
    stop music fadeout 5
    show daliablow2 with dis2
    hide daliablow1
    mc "A-A-Aaaahh f-fuck yes...!" with dissolve
    mc "Oh my god, Dalia...!"
    mc "(It slides in so easily... her throat feels tight, but there’s no resistance...)"
    d "Mmmm...!"
    show daliablow3 with dis17
    hide daliablow2
    mc "Ahhh...." with dissolve
    mc "You're basically drooling, Dalia... You like my cock that much?"
    d "Mmmph..."
    mc "You're doing an amazing job..."
    mc "Oh god..."
    mc "If you wanna stop, just give me a sign, babe..."
    d "Mmm...!"
    mc "(At first I thought she was trying to prove something, but looking at her face I can tell she's enjoying it...)"
    mc "Aaaahhh..."
    mc "Fuck, I don't think anyone could take it so deep and so fast..."
    show daliablow4 with dis17
    hide daliablow3
    mc "Oh f-fuck yeah..." with dissolve
    mc "Do you like getting your mouth fucked, Dalia?"
    d "Hmph... mmph... mmph..."
    mc "That’s it, work all that cum out..."
    mc "(And her tongue gliding on the underside of my dick feels too good, even if it barely has space to move...)"
    pause
    mc "Oh g-god... I think I'm gonna cum..."with dissolve
    mc "I can't hold it...!"
    stop music2
    play sound4 blow1
    play sound6 blow4
    scene cd 60b
    d "*Pulls away and takes several breaths* F-FUCK!" with dissolve
    play sound snow2
    play sound3 sand
    scene cd 61
    d "*Lies back on the sand* J-Jesus...!" with dis08
    d "*Panting* T-Too much... d-dick... N-Need... oxygen!"
    mc "Are you okay?"
    d "*Panting* Fuck yeah, I am..."
    d "It's just that... t-that thing is... too big..."
    d "I couldn't fucking breathe... How do they do that shit in porn!?"
    play sound sand
    show cd 62
    mc "*Getting on top of her* Oh shit, Dalia..."with dis08
    mc "You have no idea how close I am..."
    show cd 63
    d "Oh, that's too bad... poor baby [mc]..."
    show cd 62
    mc "My balls are about to explode..."
    show cd 63
    d "Stop groping me!"
    show cd 62
    mc "Your boobs are fantastic, did I ever tell you that?"
    show cd 63
    d "Never, not even once."
    show cd 65b
    mc "*Pinching her nipples* And your hard nipples give you away – you're horny as fuck..." with dis
    show cd 64
    d "*Giggles* Shut up!"with dis
    show cd 65
    mc "But it's true... isn't it?"
    show cd 64
    d "Perhaps."
    show cd 65
    mc "I want to cum on your pretty face, Dalia..."
    d ". . ."
    show cd 64
    d "{size= 22} Cum in my mouth..."with dissolve
    show cd 65
    mc "I'm sorry, what did you just say?"with dis04
    show cd 64
    d "Cum{w} in{w} my{w} mouth."
    show cd 65
    mc "Would you like that, you pervert? Are you hungry for some cum?"
    show cd 66
    d "Please..." with dis15
    show cd 67
    d "I want you to release your seed in my little mouth..."with dis12
    show cd 66 with dis12
    d "*Whispering* All of it..."with dis
    d "Pretty please..."
    d "Haven't I done such a good job?"
    scene cd 67
    mc "(Oh my god...)"with dis
    mc "Open up for me, babe..."
    play music2 blowjob2 fadein 2
    show daliablow5 with dis17
    blank "{i}Slightly opens her mouth to let your dick in." with dissolve
    mc "Oh, yeah, that's it..."
    d "Mmm..."
    mc "Ahh..."
    mc "(Her lips wrap around me like a second skin...)"
    mc "Oh god, go faster, Dalia..."
    mc "Take it all in..."
    stop music2 fadeout 2
    play music blowjob2 fadein 3
    show daliablow6 with dis15
    hide daliablow5
    mc "AAagh... yeah...!"with dissolve
    d "Mmmph... mmmph... mmph..."
    mc "Oh yeah..."
    mc "You want it so bad, don’t you?"
    d "*Moaning* Mmmmh..."
    mc "You drive me crazy when you look me in the eyes like that..."
    d "Mmmm..."
    mc "F-Fuck, I'm gonna cum so much..."
    mc "Are you sure you can take it?"
    d "Mm-hmmm...."
    stop music fadeout 2
    play music2 blowjob4 fadein 3
    show daliablow7
    hide daliablow6
    mc "*Grabbing her head with both hands and taking control of her movement* AAaahhh... fuck!" with dis15
    mc "Oh... D-Dalia..."
    mc "(Holy shit, I can feel the back of her throat with each thrust...)"
    mc "Oh god, I'm cumming..."
    mc "I'm cumming!!!"
    stop music2
    play sound cum1
    play sound2 cum2
    play sound3 cum3
    scene cd 68
    mc "*Burying your cock balls-deep into Dalia's mouth* AAAAAArgh...!" with hpunch
    play sound4 cum3
    d "Gggh...!"with hpunch
    play sound5 cum3
    d "Ghhhh...."with hpunch
    play sound6 cum3
    mc "*Still cumming* Aaahhh..."with hpunch
    play sound blow4
    show cd 69
    mc "Jesus fucking Christ..." with dis15
    mc "I came like a horse... Are you okay?"
    d ". . ."
    play sound swallow
    show cd 70
    d "*Swallows*" with dis
    d "Mm-hm..."
    mc "Good girl..."

    # CCMOD: ACHIEVEMENT: still waters
    if renpy.loadable("achievements/achievements.rpy"):
        $ award_by_name("Still Waters")

    stop music3 fadeout 7
    play music waves2 fadein 7
    show cd 71 with dis2
    d "*Wipes off her mouth* God..." with dissolve
    d "Strangely, it tastes exactly like I thought it would..."
    show cd 72
    mc "Well, well, well... so you openly admit having fantasized about how my cum tastes, huh...?" with dis12
    show cd 74
    d "Oh, shut up!"with dis15
    show cd 73
    mc "But seriously though, that was... unbelievable!"
    show cd 74
    d "By the amount of... jizz you just dropped in my tummy, I could tell you enjoyed it, yeah."
    show cd 73
    mc "My god, Dalia."
    mc "You can add this to your list of talents."
    show cd 74
    d "*Chuckles* Oh, yeah, it'd look very good on my resume."
    show cd 73
    mc "*Laughs* I'd hire you if that was part of the interview process."
    show cd 74
    d "Anyway, this was... entertaining... but we’ve gotta go now."
    d "I'd leave you here to recover, but this is still my private server! No one can be here without me."
    show cd 73
    mc "No worries, I have no interest in coming to this server if you're not on it..."
    show cd 74
    d "Thank you..."
    d "Well okay, let's go. I wanna go for a run before having dinner."
    show cd 73
    mc "Running? Didn't you just come back from the competition?!"
    show cd 76
    d "*Standing up* I’ve gotta start training NOW if I want to beat Micaela next year!" with dis15
    d "No one's gonna stop me!"
    mc "Hell yeah!"
    mc "(I'm glad she regained confidence in herself.)"
    mc "(God, that ass, though. I need to see that bouncing on top of me one day...)"
    show cd 1
    mc "You know, this was one of the best experiences of my life. We should definitely do this again sometime." with dis2
    d "Never gonna happen again."
    mc "You wanna bet? I could return the favor this time..."
    d "I'm not making any bets with you ever again either."
    mc "Aw..."
    d "And if you talk about what happened here with anyone after we leave this server, I'll murder you."
    d "I swear to god, I'll do it. I'm not kidding."
    mc "I'll k-keep that in mind."
    mc "Can I at least hold onto it in my memories?"
    d "Um... Okay, but make it a hazy memory."
    mc "*Chuckles* Fair enough."
    $ daliablowjob = True
    jump nightmare04

# Used in full incest and only sister maps, replaces meeting Annie flashback
# BA/N: modified to trigger more reliably, seems to work?  revert if it breaks anything else
    # has two call spots (mod_call_chat_18 and menurestaurant_mod) for the sake of redundancy

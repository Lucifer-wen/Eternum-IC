################################################################################
# Eternum-IC  ·  labels/preeternum_mod.rpy
# Replaces a game label; registered in maps/<group>/labels.rpy.
# Keep Bonus Mod and Multi-Mod tags ([gr], {color=[walk_points]}, ...):
# they are stripped automatically when that mod is not installed.
################################################################################

# Used in full incest and only sister maps, wholesale replacement due to interfering lines
label preeternum_mod:
    stop music2 fadeout 5
    play sound2 keys
    play music2b tictoc fadein 4
    scene welcome 6 with Dissolve(3.5)
    play sound doorclose
    mc "Go, go, go!" with dissolve
    play sound3 stairsrun
    show login 15 with Dissolve(2.3)
    play sound4 doorclose
    mc "Annie?" with dissolve
    play sound5 dooropen1
    show login 16 with dis
    a "Finally!" with dissolve
    a "Let's go, bro! We're already late!"
    mc "*Laughs* Already got your Eternum E-Suit on, I see!"
    a "Of course! Now, come on already!"
    mc "Okay, okay!"
    play sound dooropen1
    show login 17 with Dissolve(1.6)
    mc "Let's get star- Oh crap, I don't have an E-Suit yet!" with dissolve
    show login 18
    a "It should've been included with the game." with dis
    a "Did you look through everything in the box?"
    show login 17
    mc "Ohhh... that makes sense." with dis
    mc "To be honest... no, I didn't. I only took out the implant to charge it."
    mc "So... do I need to put on the whole suit?"
    show login 18
    a "Yep!" with dis
    a "I mean, technically you only really need the visor and neural implant connected, but without the suit, you might experience some bugs during your gameplay."
    a "You don’t want a buggy playthrough, do you?"
    show login 17
    mc "Hell no!" with dis
    mc "But... does that mean that you're playing right now? Are you inside Eternum?"
    show login 18
    a "Of course not! I'd be sitting still if I was, remember?" with dis
    show login 17
    mc "Oh. You always played in your room, so I never wanted to come in and bother you." with dis
    show login 19
    a "Well, I'm not playing yet, so I can remove my visor at any time." with dis
    show login 20
    a "See?" with dis
    mc "Nice!"
    show login 21
    a "Alright then, let's not waste any more time!"with dis
    a "Put on the E-Suit. I won’t look."
    mc "No need to look way, sis. I don't mind."
    a "H-hey now! We're not little kids anymore!"with hpunch
    mc "*Laughs* Okay, okay..."
    play sound clothes
    a "First I'll help you connect your neural implant and visor, and then after you're all set up, I'll go to my room to log in myself."
    a "You’re gonna start off by talking to the Eternum Lady. It’s a required step for all new players."
    a "I should be connected by the time you're done, and then all you’ll have to do is accept the invitation to my server."
    mc "Got it."
    mc "I'm ready."
    show login 22
    a "Nice! That suit looks good on you!" with dis
    a "Now sit down!"
    play sound chair1
    show login 23 with dis
    mc "And now what?" with dissolve
    a "You just have to insert the E-3X implant under your skin and then connect the other end to the visor."
    mc "T-The what?? Under my what?!"
    show login 24
    a "Don't worry, it’ll sting only a tiny bit! I bet you won't even feel it." with dis
    mc "Okay, if you sa-"
    play sound plugin
    mc "FUCK!!" with hpunch
    a "Sorry! Did that hurt?!"
    mc "N-No, no, I barely felt it..."
    a "Alright, now put on the visor..."
    play sound2 plugin
    a "This goes there..."
    play sound3 plugin
    a "And then this here..."
    a "And now..."
    play soundlow login
    show evisor
    pause 3
    mc "Wow!" with dis
    a "Is it working?"
    mc "Yeah! I mean, I don't know, all I see is blue."
    hide evisor
    show login 25
    a "Then it's working! Awesome! You're officially connected to Eternum!" with dis
    a "This will only happen on your very first time, don't worry. After that, the loading will be much faster."
    a "You should be getting access any moment now..."
    a "First, you'll lose the sense of feeling in your legs."
    a "After that, your sense of hearing will seem to fade away."
    a "Lastly, your vision will slowly start to blur and then you won’t be able to see this room anymore."
    stop music2b fadeout 3
    mc "Hmmm... now that you mention it, it does kind of feel like my legs have fallen asleep or something..."
    show login 26 with dis
    pause
    mc "Hmm? Three what?" with dissolve
    mc ". . ."
    show login 27
    mc "Oh damn, I can't hear you!" with dis
    mc "I can't hear a thing!"
    mc "Two what? Is it something important?"
    show login 28
    mc "Hey, sis?!" with dis
    mc "C-Can we stop for a second?"
    mc "Oh shit, I forgot to go to the bathroom..."
    mc "I hope I don’t lose control of my bowels next..."
    show login 29
    mc "Annie!"with dis
    mc "Why are you making that face?"
    mc "Is something wrong?!"
    jump eternum

################################################################################
# Eternum-IC  ·  labels/welcome_mod.rpy
# Replaces a game label; registered in maps/<group>/labels.rpy.
# Keep Bonus Mod and Multi-Mod tags ([gr], {color=[walk_points]}, ...):
# they are stripped automatically when that mod is not installed.
################################################################################

# Used in full incest and only sister maps, replaces a few short lines that would affect other lines and switches a few MC lines to Annie
label welcome_mod:
    play sound carstop fadein 2
    stop musicb fadeout 5
    show welcome 1 with Dissolve(4.5)
    pause 2
    play music2 romantic1
    n "Here we are!" with dissolve
    mc "Wow... the memories..."
    mc "(I still remember this place like it was yesterday...)"
    mc "(Nancy used to pick me up after school and we'd come here.)"
    mc "(Each day I would spend the afternoon playing with her and Dalia. We had dinner every night at eight, and then Nancy drove me home once it got late.)"
    mc "(Now I can't help but feel a little bad for not keeping in contact with them...)"
    mc "(She would always call me on my birthday, but... aside from that, I never reached out. I have to make it up to her somehow.)"
    play sound cardoor
    show welcome 2b with Dissolve(1.5)
    play sound2 cardoor
    show welcome 2
    n "Brings back memories, doesn't it, [mc]?" with dissolve
    show welcome 2b
    mc "It does! It feels like I’m home again."
    show welcome 2
    n "I told you that when you left [mc]... this will always be your home!"
    show welcome 2b
    mc "I know. Thank you, Nancy."
    show welcome 3
    a "WOW... it's so nostalgic!" with Dissolve(1.5)
    n "Do you like it, Annie?"
    a "This place looks awesome! Are you rich?!"
    n "*Laughs* No, I wish. Houses in Kredon are not that expensive."
    a "It's beautiful! I'm used to living in a flat, so this looks like a palace to me!"
    n "My husband and I bought it when I was pregnant with Dalia."
    n "Although he left before she was born, so I was left paying the mortgage all by myself..."
    n "*Clears throat* But that's a story for another day!"
    n "Come on, let's go in quickly before it starts to rain."
    show welcome 4
    n "You first, [mc]!" with Dissolve(1.3)
    a "Rain?"
    show welcome 5
    a "Those don't look like rain clouds to me." with dis
    n "It rains almost every day in Kredon."
    mc "Oh... Now that you’ve mentioned it... Yeah, I guess I do remember the rain."
    n "It's almost a miracle it was sunny today."
    n "Believe me, I've learned to read this sky. It'll start to rain soon."
    a "That's cool! I love rainy days!"
    n "*Laughs* You say that now, but you’ll get tired of them after a while."
    show welcome 4
    n "Alright, let's go! Dalia and Penelope will be inside waiting for us!" with dis
    mc "Can't wait!"
    play sound keys
    stop music2 fadeout 3
    play music2b tictoc fadein 4
    show welcome 6 with Dissolve(2.5)
    play sound2 doorclose
    n "Dalia! Penelope! We're here!" with dissolve
    mc "Hey! You still have that painting you made!"
    a "Did you paint that?!"
    n "Yeah, I used to paint in my free time, but I haven't done anything in years."
    a "It's still impressive!"
    show welcome 7
    mc "Everything looks like it hasn’t changed a bit... Damn, it feels so good to be back." with Dissolve(1.2)
    mc "Is Dalia still the same hyperactive, pigtailed girl that I remember?"
    a "*Laughs* And Penelope the preteen that was too \"cool\" to play with her younger siblings?"
    n "Well... see for yourself!"
    show welcome 8
    n "Dalia! Penelope!!" with hpunch
    n "Come here!"
    play soundlow dooropen3
    p "*Upstairs* Mom!"
    play soundlow doorclose
    d "*Upstairs* Mom?!"
    p "*Upstairs* Finally!"
    d "*Upstairs* She's here!"
    p "*Upstairs* Get out of my way, I'm first!"
    d "*Upstairs* What?! I'm first! Back off!"
    p "*Upstairs* Don't push me!"
    play sound stairsrun
    pause 1.8
    show welcome 9 with dis
    play sound2 slam
    p "I SAID I'M FIRST!" with hpunch
    d "SCREW YOU!"
    show welcome 10
    n "Wow, girls!" with Dissolve(1.2)
    n "I wasn't expecting you to be so excited to meet [mc] again!"
    d "Huh?"
    play music2 happy3 fadein 3
    stop music2b fadeout 5
    show daliapen_presentation with Dissolve(1.3)
    pause 3.2
    show pendaliap2
    pause 1
    $ daliau = True
    $ penelopeu = True
    p "Who?" with dissolve
    hide daliapen_presentation
    d "[mc]? Annie?"
    play soundlow whoosh3
    show pendaliap
    p "Oh... O-Of course! [mc]!"
    d "Oh, y-yeah, so excited! Hi [mc]!"
    p "It's been a while!"
    d "Yeah, welcome back!"
    mc "Thanks!"
    a "So good to see you, sisters!"
    d "Same here!"
    p "Yes! So good!"
    mc "Yeah!"
    d "Good!"
    p "Good, yeah!"
    d "Good..."
    play soundlow whoosh3
    show wipe2
    p "Okay, Mom, I need to ask for a favor!"
    p "PLEASE!"
    hide pendaliap
    hide wipe2
    hide pendaliap2
    show welcome 14
    d "Mom! Listen to me first! It's urgent!"
    show welcome 12
    p "That can wait! I need help!"
    show welcome 13
    n "*Sighs*" with dissolve
    n "What happened now?"
    show welcome 12
    p "I need the car! Just for a couple of hours! My entire career depends on it!"
    show welcome 14
    d "I need my running shoes! I can't find them! They say it's going to rain in half an hour!"
    show welcome 15
    n "Both of those things can wait! You didn't even welcome [mc] and Annie properly!"
    n "They're gonna live with us for a whole year. You know that, right?"
    show welcome 12
    p "But we just did!"
    show welcome 13b
    p "[mc]! I can't wait to properly meet you!" with dis
    p "I wish I could stay, but I really need to go!"
    show welcome 13a
    p "Oh, and you must be Annie! Nice to meet you too!"
    a "Thank you!"
    d "Welcome to the family!"
    d "By the way, I love your haircut!"
    a "*Giggles* Thank you so much!"
    show welcome 13c
    d "Damn [mc], you look... tall!"
    mc "Thanks, Dalia. You look... tall too."
    mc "Taller than you used to be, at least."
    d "I'm sure we'll have so much fun later reminiscing about the old days, but I have to complete my training now."
    d "Y-You don't mind, do you?"
    d "PLEASE?!"
    show welcome 13b
    p "Of course he doesn't mind!"
    p "You wouldn't want to destroy my career, right?"
    p "RIGHT?!"
    # default conver1 = False  (already defined by the base game)
    menu:
        with dis
        "Ask them to stay":
            mc "Well, I was expecting you to stay and hang out today..." with dis
            mc "Come on, I'm sure your other plans can wait."
            show welcome 13bbb
            p "Ugh..." with dis
            p "Thank you for your help, [mc]."
            p "I can see you're a cool one, jeez..."
            show welcome 12
            p "Don't listen to him, Mom!" with dis
        "Ask for a favor in return":
            mc "Well, maybe if you do me a simple favor later, I won’t mind you leaving..." with dis
            show welcome 13bbb
            p "Um... excuse me?" with dis
            p "A favor?"
            p "Do you think we're making a deal or something?"
            p "I was asking for support, not permission."
            p "I can see you're a cool one, jeez..."
            show welcome 12
            p "Don't listen to him, Mom!" with dis
        "{color=[walk_points]}Let them go [pink][mt](Penelope, Dalia +1)":
            mc "Sure, no worries. I was going to sleep early anyway." with dis
            mc "We can talk tomorrow!"
            $ conver1 = True
            $ penelope_points += 1
            $ dalia_points += 1
            play sound "beat.ogg"
            show welcome 13bb
            show heartr at topleft
            with dis
            hide heartr
            p "See?!" with dissolve
            p "Even [mc] is asking you to let us go!"
            show welcome 13c
            d "Because he's cool! It's good to see the city didn't change you, [mc]." with dis
    show welcome 13
    n "*Sighs* What do you need the car for?" with dis
    show welcome 16
    p "Gucci is doing a casting call for female models at the mall!" with dis
    p "This is the opportunity I've been waiting for!"
    p "My chance to become a professional model!"
    p "To finally make my dreams come true!"
    show welcome 12
    p "Please, Mom!" with dis
    show welcome 13
    n "Hmm... And they’re only doing it today?"
    show welcome 12
    p "Yes!"
    show welcome 13
    n "And you won’t have to wear anything risque right? Won’t be wearing only your underwear or something crazy?"
    show welcome 12
    p "Of course not! What do you take me for?"
    n "Hmm..."
    show welcome 13
    n "Okay, okay, take the keys..."
    n "But I want you home before 10."
    n "And don't talk to any strangers outside of the casting call!"
    show welcome 12
    p "Mom! I'm not 10 years old anymore!"
    show welcome 16
    p "But thank you! I'll be right back, I promise!" with dis
    p "Bye!"
    show welcome 17 with dis
    play sound doorclose
    n "Well then, what's the matter with you?" with dissolve
    d "Where are my running shoes?! The ones that can get wet!"
    n "They're next to the garage door, but you're not going anywhere."
    d "Mom!! You can't do this to me!"
    d "I need to run 10 miles every day or I'll stay behind!"
    d "The gym's annual competition is just two weeks away!"
    n "So what's the big deal? You're already one of the best athletes in town!"
    show welcome 18
    d "But not the best. That damn Micaela always lifts more weight than I do!" with dis
    d "I can't beat her at that, but I can beat her at the run if I train every day. Perhaps in squats too."
    d "If I skip a single training day, she could humiliate me again like last year. I'm not gonna let that happen."
    show welcome 17
    d "Please, Mom!" with dis
    n "Okay, okay... you can go, but same as your sister: I want you home before 10."
    d "Yes! I won’t be a minute late!"
    d "Thanks Mom, you're the best!"
    d "Love ya!"
    show welcome 19 with Dissolve(1.5)
    play sound doorclose
    n "*Sighs*" with dissolve
    n "What am I gonna do with these two..."
    show welcome 20
    n "I'm so sorry guys, this is not what I wanted to happen..." with dis
    mc "Don't worry about it, Nancy!"
    if conver1:
        mc "As I said, I think I'm going to sleep very early today."
    n "Annie, you must have gotten the wrong impression of my daughters..."
    show welcome 21
    a "Not at all! They both seem really nice!"
    a "For tonight, I’d rather just unpack all my things and freshen up a bit. We have plenty of time to get to know each other in the days to come!"
    show welcome 24b
    n "You're so nice, Annie. Is there anything I can do for you?"
    show welcome 21
    a "Well, since you asked... What's the WiFi password?"
    show welcome 22
    mc "Ah... still planning to log into Eternum?" with dis
    a "*Giggles* I’m just going to check to make sure everything is still working..."
    mc "Sure..."
    show welcome 24b
    n "Oh, you play Eternum too?"
    n "Dalia is really hooked on that game."
    show welcome 23
    a "REALLY?!" with hpunch
    show welcome 24
    a "Oh boy, this is great news!" with dis
    show welcome 24b
    n "Sometimes I think Dalia does nothing all day except play Eternum and go to the gym."
    n "Maybe you can play together sometime."
    show welcome 24
    a "Of course!"
    a "I'll invite her to my favorite server: Ion!"
    a "Wait! No! Plains of Denaria!"
    a "No, no! Xala's Moon!"
    show welcome 26
    mc "*Yawns* Well, I think I'm off to bed." with dis
    show welcome 25
    n "What?!" with dissolve
    n "Without any supper?"
    mc "Yeah..."
    mc "I'm sorry, I’m having a hard time keeping my eyes open."
    mc "I couldn't sleep on the plane, nor on the train ride from the airport."
    show welcome 26
    n "It's okay honey, I understand. Of course you can go to sleep." with dis
    n "Your room will be on the second floor—the last one on the right."
    mc "Ah, I remember that room! It was the one with a lot of natural light."
    n "That’s the one! So please, make yourself at home!"
    show welcome 24b
    n "Well, since [mc] seems to remember where everything is already... Do you want a tour of the house, Annie?"with dis
    show welcome 24
    a "I'd love that!"
    mc "Okay! I'll leave you two alone! Good night, girls."
    show welcome 22
    a "Goodnight [mc]! Sweet dreams!" with dis
    show welcome 26
    n "Tomorrow is your first day at your new school, so it's probably a good idea to get a good night’s rest."
    n "Goodnight, [mc]."
    mc "See you tomorrow!"
    jump dream1

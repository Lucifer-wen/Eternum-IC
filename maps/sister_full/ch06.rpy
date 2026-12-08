################################################################################
# Eternum-IC map  ·  group `sister_full`  ·  ch06
# Annie as sister - used by Full Incest (on top of `mom`)
# Format: see core/syntax.rpy
################################################################################

icmod map sister_full:

    # v0.6 script6.rpy

    # AS script6:229 (d)
    "Truth is, you do look really good, Annie!":
        "Truth is, you do look really good, sis!"

    # AS script6:243
    "Private Annie Winters reports!":
        "Private Annie [lastname] reports!"

    # AS script6:249 (a)
    "T-Thank you, sir, ma'am, sir.":
        "T-Thank you, Mo-sir, ma'am, sir."

    # AS script6:655 (p)
    "Nice job, Annie!":
        "Nice job, lil sis!"

    # AS script6:1674 {inject}
    # working in why annie didn't go too, elaborated later on
    # Bonus Mod
    # Multi Mod
    # script6:1674, same as original
    "I thought I'd be way more homesick.":
        "I thought I'd be way more homesick." at script6:1674 or script6:1684:
            show ep 41
            a "I told you you booked it too soon!" with dis
            show ep 40
            mc "Yeah, I might’ve rushed a bit since the ticket was cheap."

    # AS script6:1678
    "How was your father?":
        "How was Dad?"

    # AS script6:1767
    "Wow, how come you don’t get this excited when you're playing with your beloved sister?":
        "Wow, how come you don’t get this excited when you're playing with your beloved older sister?"

    # AS script6:1785
    "Good night!!":
        "Good night bro!!"

    # AS script6:1804
    "Right now? With Penelope, Dalia, and Annie in the house?":
        "Right now? With your sisters in the house?"

    # AS script6:1975
    "[mc]...? What are you doing here?!":
        "Bro...? What are you doing here?!"

    # AS script6:2004
    "It's just... that... well, I was shocked at first since we had {i}never{/i} seen each other naked, and all that.":
        "It's just... that... well, I was shocked at first since the last time I saw you naked was {i}so long{/i} ago."

    # AS script6:2008 (no)
    "A bit striking because I {i}never{/i} saw you naked before either.":
        "A bit striking because I {i}never{/i} saw you naked before."

    # ========== START Murder Mystery ==========
    # adding this just to note that this section is organized by script line, and does not really reflect the order the events actually play out in game

    # AS script6:3524
    "What? Annie?":
        "What? Sis?"

    # AS script6:3536
    "Elementary, my dear [mc].":
        "Elementary, my dear brother."

    # AS script6:3689
    "Well, you should still get it, [mc].":
        "Well, you should still get it, bro."

    # AS script6:4970
    "We're just... friends.":
        "Delilah's just... a friend. And Annie's my sister."

    # AS script6:4975
    "Are you seriously telling me you have those two fun-sized cuties around you and you're not doing anything with them?":
        "What a shame. I couldn't imagine having these two fun-sized cuties around me and not doing anything with them."

    # AS script6:5473
    "Um... Annie? We have a problem.":
        "Um... Sis? We have a problem."

    # AS script6:5474
    "Wow, come here, [mc]!":
        "Wow, come here, bro!"

    # AS script6:5504
    "Oh, thanks for the reassurance, [mc]! I feel much, much better now!":
        "Oh, thanks for the reassurance, brother! I feel much, much better now!"

    # AS script6:5523
    "Can you focus and stop being a pig?!":
        "Can you focus and stop being a pervert?!"

    # AS script6:5739 (a) {specific}
    # Excludes script:3745 (d), script3:734 (no)
    # Bonus Mod
    # Multi Mod
    "[mc]!!":
        "Bro!!" at script6:5739 or script6:5775 or script6:5767

    # ========== END Murder Mystery ==========

    # AS script6:5970
    "*Knocking on the door* Annie?":
        "*Knocking on the door* Sis?"

    # AS script6:6012
    "B-But thank you.":
        "B-But thank you, bro."

    # AS script6:6014
    "Penelope has been teaching me different ways to style it too.":
        "Penny has been teaching me different ways to style it too."

    # AS script6:6026 {inject}
    # adding why Annie didn't go with you
    # Bonus Mod
    # Multi Mod
    "*Eating another cookie* Mm-yeah, people mentioned how much my hair had grown during my visit too.":
        "*Eating another cookie* Mm-yeah, people mentioned how much my hair had grown during my visit too." at script6:6026 or script6:6064 or script6:6054:
            mc "They were also really surprised that you didn’t come with me."
            show eaa 11
            a "*Laughs* True, I don’t think we’ve been apart for this long before."
            a "Sorry to make you go alone, but I knew I wouldn’t be ready to go back so soon."
            show eaa 10
            mc "Nah, you were right about that. Though was kind of interesting to be completely on my own for once."

    # AS script6:6031 {inject}
    # Bonus Mod
    # Multi Mod
    "I don't care if I find discounted plane tickets again, I have no reason to go back there.":
        "I don't care if I find discounted plane tickets again, I have no reason to go back there." at script6:6031 or script6:6069 or script6:6059:
            show eaa 11
            a "Ouch. I’m telling Grandpa and Grandma that next time they call."
            show eaa 10
            mc "*Laughs* Okay, maybe two reasons."

    # AS script6:6033
    "And how was your dad?":
        "And how was Dad?"

    # AS script6:6035
    "My dad...?":
        "Dad...?"

    # AS script6:6050
    "Tell Na-":
        "Tell Annie and Na-"

    # AS script6:6063
    "So... yeah, you know how my father is.":
        "So... yeah, you know how Dad is. Couldn’t even get his own kids’ names right..."

    # AS script6:6065
    "Awh, I'm so sorry, [mc]...":
        "Awh, I'm so sorry, bro..."

    # AS script6:6066
    "I can’t imagine how that must’ve felt after traveling all that way.":
        "That must've really hurt to hear now that we’ve reunited with them."
    #"I know a part of us is always hoping to get a bit more from him.",

    # AS script6:6087 (menu)
    "You know dads can be real assholes":
        "You know Dad can be a real asshole"

    # AS script6:6088
    "You know as well as I do that dads can be real assholes.":
        "You know as well as I do that Dad can be a real asshole."

    # AS script6:6090
    "W-Well... it's true that my dad has been working a lot all his life and he's been a bit absent, but... he's always cared about me.":
        "W-Well... it’s true that Dad’s always been pretty absent because of work, but..."

    # AS script6:6091
    "And he thinks highly of you!":
        "We still had our grandparents! And Chang’s parents too!"

    # AS script6:6093
    "Well... yeah, I guess that's different.":
        "Well... yeah. At least we had some adults looking out for us. Even if we didn't see them very often."

    # AS script6:6094
    "That came out wrong, I'm sorry.":
        "Grandpa and Grandma miss you by the way."

    # AS script6:6096
    "No worries! I know you didn't mean it in a bad way.":
        "I miss them too! I'll need make it up to them sometime."

    # AS script6:6190
    "*Laughs* Don't be so dramatic.":
        "*Laughs* Don't be so dramatic, sis."

    # AS script6:6215 {specific}
    # Excludes script:8614 (n)
    # Bonus Mod
    # Multi Mod
    "Good night, [mc]!":
        "Good night, bro!" at script6:6215 or script6:6253 or script6:6243

    # AS script6:6218 {specific}
    # Excludes script6:5866 (no) and script6:3453 (mc)
    # Bonus Mod
    # Multi Mod
    "Good night, Annie!":
        "Good night, sis!" at script6:6218 or script6:6256 or script6:6246

    # AS script6:6256
    "Y-You know what I mean!":
        "N-No, I just– y-you know what I mean!"

    # AS script6:6278
    # Disabled for impact
    #"You need to be more direct, Annie.":
    #    "You need to be more direct, sis.",

    # AS script6:6338
    "I’ll never get tired of seeing your gorgeous body, Annie.":
        "I’ll never get tired of seeing your gorgeous body, sis."

    # AS script6:6399
    "I... I'm n-not sure I'm ready, [mc].":
        "I... I'm n-not sure I'm ready, bro."

    # AS script6:6414
    # Overwritten by AS script2:3865, okay
    # "Oh Annie..." -> "Oh sis..."

    # AS script6:6426
    "I’m dying to taste you, Annie.":
        "I’m dying to taste you, sis."

    # AS script6:6427
    "[mc], I... I-I'm not sure if I'm ready for that either!":
        "Brother, I... I-I'm not sure if I'm ready for that either!"

    # AS script6:6440
    "Oh [mc]... that feels...":
        "Oh brooo... that feels..."

    # AS script6:6450
    "You begin to taste every inch of Annie, spreading her tight lips as you gracefully move your tongue back and forth.":
        "You begin to taste every inch of your twin sister, spreading her tight lips as you gracefully move your tongue back and forth."

    # AS script6:6454
    "Oh my god, [mc]...":
        "Oh my god, bro..."

    # AS script6:6471
    "[mc]. . . . . . . . . . . \ . !":
        "Broooo. . . . . . . . . . . \ . !"

    # AS script6:6486
    "AAaahh... oh god [mc]... I think I'm gonna... C-CUM...":
        "AAaahh... oh god bro... I think I'm gonna... C-CUM..."

    # AS script6:6488
    "[mc]! You’re gonna make me...":
        "Bro! You’re gonna make me..."

    # AS script6:6556
    # Overwritten by AS script2:3865, okay
    # "Oh Annie..." -> "Oh sis..."

    # AS script6:6559
    "I can feel you pulsing, [mc]...":
        "I can feel you pulsing, bro..."

    # AS script6:6605
    "Yeah... keep going... suck it as hard as you can, babe...":
        "Yeah... keep going... suck it as hard as you can, sister..."

    # AS script6:6627
    "*Panting* Annie...?":
        "*Panting* Sis...?"

    # AS script6:6644
    "You grab Annie's head and start fucking her mouth. You can hear her choking with each thrust, but Annie's throat willingly takes all of you.":
        "You grab your sister's head and start fucking her mouth. You can hear her choking with each thrust, but Annie's throat willingly takes all of you."

    # AS script6:6657
    "The sweet, innocent, little girl I've known for years...":
        "My sweet, innocent, little twin sister..."
    #"The sweet, innocent, little girl I've known my entire life...",

    # AS script6:6666
    "Come on Annie, you're gonna miss the entire movie!":
        "Come on sis, you're gonna miss the entire movie!"

    # AS script6:6681
    "AAAAargh... fuck, Annie...":
        "AAAAargh... fuck, sis..."

    # AS script6:6687
    "You better take care of my little girl while you're in the USA, [mc].":
        "You better take care of your sister while you're in the USA, [mc]."

    # AS script6:6688
    "Rest assured Mr. Winters, I won’t let anything happen to her!":
        "Rest assured Grandpa, I won’t let anything happen to her!"

    # AS script6:6689
    "I'll take care of Annie as if she was my sister!":
        "I'll always take care of Annie!"

    # AS script6:6700
    "Oh GOD, Annie, I'm gonna fucking cum!":
        "Oh GOD, sis, I'm gonna fucking cum!"

    # AS script6:6718
    "*Panting* Do it... empty y-yourself all over me, [mc]...":
        "*Panting* Do it... empty y-yourself all over me, bro..."

    # AS script6:6719
    "Oh god Annie, I'm...":
        "Oh god sis, I'm..."

    # AS script6:6750
    "Goddammit Annie... that was mind-blowing.":
        "Goddammit sis... that was mind-blowing."

    # AS script6:6757
    "Well, I'm sure Dalia and Penelope would knock before entering your room.":
        "Well, I'm sure Dalia and Penny would knock before entering your room."

    # AS script6:6762
    "Imagine if Nancy had caught us... she'd kick us out of the house!":
        "Imagine if Mom had caught us... she'd go feral! We'd be kicked out a-and maybe even disowned!"

    # AS script6:6766
    "Why would she? We weren't doing anything wrong.":
        "She loves us too much to do anything like that."

    # AS script6:6770 base map override
    "Don't be nasty!":
        "Don't be nasty!"

    # AS script6:6787
    "Good night, Annie.":
        "Good night, sis."

    # ========== START Fuck Marry Kill ==========

    # AS script6:10185 (d)
    "And then I'd fuck... Annie.":
        "And then I'd marry... Annie."

    # AS script6:10185 (d)
    "She's so cute. She’s small, but... in a hot way. You know what I mean?":
        "She’s so small and cute. Imagine having that adorable girl by your side all the time... though I suppose you already know what that’s like."

    # AS script6:10185 (d)
    "You said fuck twice.":
        "You said marry twice."

    # ========== END Fuck Marry Kill ==========

    # -----------------------------------------

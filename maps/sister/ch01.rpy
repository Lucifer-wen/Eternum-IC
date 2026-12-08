################################################################################
# Eternum-IC map  ·  group `sister`  ·  ch01
# Annie as sister - used by "Annie as Sister" alone
# Format: see core/syntax.rpy
################################################################################

icmod map sister:

    # -----------------------------------------
    # Annie is MC’s twin sister, no incest with Nancy, Penny, Dalia.
    # Annie has same last name as MC
    # Annie’s father and mother mentions converted to paternal grandparents
    #     MC's grandparents canonically exist in UK (script6:1392)
    # Original map, reworked from full incest map
    # -----------------------------------------
    # Character Notes
    # Annie has been playing for 3 years (script:8183)
    # MC and Annie are close, using bro/sis often
    # revert to names when being more serious
    # -----------------------------------------
    # OS script:0000 = Only Sister map, RPY file:Line Number
    #     Numbers based on v0.9.5, subject to change in future updates
    # Tags based who the line is about contextually, not always the speaker.
    # Selectively applied for clarification
    # (menu) = Choice menu line
    # (mc) = MC line
    # (n) = Nancy line
    # (p) = Penelope line
    # (d) = Dalia line
    # (a) = Annie line
    # (x) = Alex line
    # (l) = Luna line
    # (no) = Nova line
    # (ca) = Calypso line
    # -----------------------------------------
    # Code tags
    # {specific} = use of Variant 2 to target specific lines
    # {inject} = use of Variant 3 to inject new lines
    # -----------------------------------------
    # LW/N = Lucifer_W's notes
    # l9/N = l9453394's notes
    # BA/N = BlueArrow's notes
    # -----------------------------------------
    # -----------------------------------------

    # v0.1 script.rpy

    # OS script:948
    "My name is [mc] [lastname]. I was born in the city of Kredon, a relatively small town on the west coast of the United States.":
        "My name is [mc] [lastname]. I was born as a twin in the city of Kredon, a relatively small town on the west coast of the United States."

    # OS script:950
    "My mother left shortly after I was born and my dad was never around much because he was always so focused on his job.":
        "My mother left shortly after my twin and I were born and my dad was never around much because he was always so focused on his job."

    # OS script:957
    "He had to work to support us both. Heaven knows where I'd be without him.":
        "He had to work to support the three of us. Heaven knows where we'd be without him."

    # OS script:1046
    "(Annie is a close friend from my childhood.)":
        "(Annie is my younger twin sister.)"

    # OS script:1047
    "(When I moved from Kredon, she was my next-door neighbor and the first person I met, along with Chang.)":
        "(When we moved from Kredon, all we had were each other until we met Chang.)"

    # OS script:1048
    "(We quickly bonded after discovering we both had something in common... the absence of our parents.)":
        "(We found out our grandparents also lived in the UK. They loved to pamper us when they could, but rarely were able to visit.)"

    # OS script:1049
    "(Her father was a traveling salesman and her mother was a flight attendant, so she almost never got to see the two of them.)":
        "(With our father always off working, it was pretty much just the two of us at home most of the time.)"

    # OS script:1050
    "(We were both lost... and lonely.)":
        "(We gave each other stability in those lonely times.)"

    # OS script:1051
    "(After finding a companion within each other, we’ve been inseparable ever since.)":
        "(As cliche as it may be for twins, we've naturally become inseparable ever since.)"

    # OS script:1053
    "(Because of how close we were, people always believed we were dating... but the truth is, we're just friends.)":
        "(Because of how close we were, people liked to joke that we would've make a great couple... but the truth is, we're just siblings.)"

    # OS script:1054
    "(I mean… she's cute, and we love spending time with each other, but I've never tried to make a move on her.)":
        "(. . .)"

    # OS script:1055 {inject}
    # Bonus Mod
    # Multi Mod
    # script:1055, same as original
    "(I could never do it.)":
        "(Well... she is cute... and we love spending time with each other...)" at script:1055 or script:1092:
            mc "(I mean, if–){nw=0.8}"

    # OS script:1056
    "(She'd probably freak out if I did.)":
        "(NO.{w=0.5} Stop it.{w=1} She'd probably freak out if I did.)"

    # OS script:1059
    "(It would be... weird for us. Yeah! That's the word. Weird.)":
        "(It would be... wrong. Very wrong! We're twins after all.)"

    # OS script:1060
    "(It's just not the kind of relationship we have.)":
        "(Why am I even thinking about this!?)"

    # OS script:1080
    "I can't wait to see her. I hope she recognizes me.":
        "I can't wait to see her. I hope she recognizes us."

    # OS script:1085
    "(Nancy used to be my babysitter in Kredon. Since my father was always working, I can recall more memories with her than with my dad.)":
        "(Nancy used to be our babysitter in Kredon. Since our father was always working, I can recall more memories with her than with our dad.)"

    # OS script:1086
    "(I used to spend the entire afternoon playing with Nancy and her daughter Dalia, but then we had to move and ended up losing touch.)":
        "(We used to spend the entire afternoon playing with Nancy and her daughter Dalia, but then we had to move and ended up losing touch.)"

    # OS script:1089
    "(Come to find out, she actually had 2 rooms available, so Annie will have a place to stay as well!)":
        "(Come to find out, she actually had 2 rooms available, so Annie and I could stay together!)"

    # OS script:1090
    "(She’s actually been the one who’s been coordinating with Nancy over the phone, even though they didn’t know each other beforehand.)":
        "(Annie’s actually been the one who’s been coordinating with Nancy over the phone, I didn't have to do anything.)"

    # OS script:1093
    "Do you think she will like me?":
        "I'm really excited, do you think everything will go well?"

    # OS script:1095
    "Nancy? Of course!":
        "Don't worry sis, it'll be alright."

    # OS script:1096
    "Don't worry about it, Annie. I haven't seen her in over 10 years, so it’ll probably feel like I’m meeting her for the first time too!":
        "And anyways, it's not like it's a stranger we're meeting, it's our old babysitter."

    # OS script:1157
    "You should go to sleep too, Annie. We have to wake up early tomorrow.":
        "You should go to sleep too, sis. We have to wake up early tomorrow."

    # OS script:1179
    "You're nothing but a big ball of envy because your best friend can play Eternum and you can't since you didn't save any money.":
        "You're nothing but a big ball of envy because your dear sister and bestie can play Eternum and you can't since you didn't save any money."

    # OS script:1184
    "B-Best friend?":
        "B-Bestie?"

    # OS script:1220
    "But that doesn't mean you aren’t also my best friend, Annie!":
        "But that doesn't mean you aren’t also my best friend, Annie! And my precious twin sister!"

    # OS script:1241
    "We've been through too much together, Annie.":
        "We've literally been together since birth, sis."

    # OS script:1254
    "You're my best... male friend!":
        "You're my best... male friend! Basically my brother!"

    # OS script:1262
    "Ahh, it's a deal, my friend!":
        "Ahh, it's a deal, bro!"

    # OS script:1339
    "Hello everyone! Annie is here!":
        "Hello everyone! Annie is back!"

    # OS script:1344
    "I know you're excited Annie, but I'd appreciate it if you could at least carry your hand baggage!":
        "I know you're excited sis, but I'd appreciate it if you could at least carry your hand baggage!"

    # OS script:1347
    "It's just that I'm excited to discover the town where you grew up!":
        "It's just that I'm excited to be in our hometown again!"

    # OS script:1348
    "Well, I left this place when I was 8, so I don’t really remember anything.":
        "Well, I understand, but we left this place when we were 8, so I don't really remember anything."

    # OS script:1363
    "I’ve never had a chance to come back ‘til now, so I'm excited to relive all my childhood memories!":
        "We’ve never had a chance to come back ‘til now, so I'm excited to relive all our childhood memories!"

    # OS script:1757
    "Mission failed, [mc]...":
        "Mission failed, bro..."

    # OS script:1762
    "You must be Annie!":
        "Annie! Come here and let me see that adorable face!"

    # OS script:1763 (n)
    "Is that right?!":
        "It's been so long!"

    # OS script:1765
    "You're even cuter than I imagined! Your voice matches your appearance so much!":
        "You're even cuter than when I last saw you. You've grown so much!"

    # OS script:1766 (a)
    "T-Thank you, miss.":
        "T-Thank you, Nancy."

    # OS script:1767
    "It’s me, Nancy! Even though we’ve only been speaking on the phone for the past few days, I feel like we’ve been becoming good friends already! Isn't that right, Annie?":
        "It's so good to see the two of you after all these years."

    # OS script:1769 (a)
    "Definitely! I’d say we’ve been hitting it off pretty well!":
        "Same here, Nancy!"

    # OS script:1770 (a)
    "It's so nice to finally meet you!":
        "It's so nice to finally see you again!"

    # OS script:1777 (a)
    "No worries, miss! I'm sure it'll be more than enough!":
        "No worries, Nancy! I'm sure it'll be more than enough!"

    # OS script:1779
    "I hope so! And please, just call me Nancy!":
        "I sure hope so!"

    # OS script:1781
    "Okay! Thank you, Nancy!":
        "I remember your rooms being pretty spacious when we stayed over."

    # OS script:1783
    "Have you ever been to the USA before, Annie?":
        "*Laughs* You two were also much smaller back then. Do you remember your time in the USA, Annie?"

    # OS script:1785
    "Never! But I’ve always wanted to visit. [mc] has always spoken very well of his time in Kredon.":
        "Kind of, but it's been so many years."

    # OS script:1786
    "And of his babysitter!":
        "But I do remember all the fun we had playing together!"

    # OS script:1790
    "Yeah, since my Dad was constantly working, I've always said you were like a parent to me.":
        "Yeah, since our Dad was constantly working, we've always said you were like a parent to us."

    # OS script:1793
    "Now I work in a laboratory, but back then I was still finishing my thesis. Thankfully [mc]'s father came along and offered me the babysitting gig.":
        "Back then I was still finishing my thesis. Thanks to your father offering me the babysitting gig, I had the flexibility to take care of my daughters at the same time."

    # OS script:1794
    "It was not only well-paid, but also allowed me the flexibility to take care of my daughters at the same time. And for me, being a single mother, that was essential.":
        "Since you left, I've started working in laboratory. It pays pretty well."

    # OS script:1796
    "You have 2 daughters, right?":
        "That's great! So how are your daughters doing?"

    # OS script:1798
    "Yes, Dalia and Penelope. Penny was a little older when I was [mc]'s nanny, so she used to play on her own, but Dalia got very close to him!":
        "They're both doing well! Penelope's in college and Dalia will going to school with you. I remember the the two of you and Dalia were very close as children."

    # OS script:1802
    "But then, after my daughters grew up, I was able to start a better job within a local company.":
        "Yes... in the beginning I worked a lower-paying job but now that those two are older, I was able to start a better job within a local company."

    # OS script:1821
    "Alright then! Let's go to the car! Dalia and Penelope are dying to see you again!":
        "Alright then! Let's go to the car! Dalia and Penelope are dying to see you two again!"

    # ========== START label mod "welcome_mod" ==========
    # line numbers for both files

    # OS script:1842 IncestLables:23
    "(Nancy used to pick me up after school and we'd come here.)":
        "(Nancy used to pick us up after school and we'd come here.)"

    # OS script:1843 IncestLables:24
    "(Each day I would spend the afternoon playing with her and Dalia. We had dinner every night at eight, and then Nancy drove me home once it got late.)":
        "(Each day we would spend the afternoon playing with her and Dalia. We had dinner every night at eight, and then Nancy drove us home once it got late.)"

    # OS script:1845 IncestLables:26
    "(She would always call me on my birthday, but... aside from that, I never reached out. I have to make it up to her somehow.)":
        "(Nancy would always call us on our birthday, but... aside from that, I never reached out. I have to make it up to her somehow.)"

    # OS script:1858 (a)
    # replaced by IncestLables:39

    # OS script:1859 IncestLables:40
    "Do you like it, Annie?":
        "Do you remember it, Annie?"

    # OS script:1860 IncestLables:41
    "This place looks awesome! Are you rich?!":
        "Yes, this place looks just like I remember! It's so beautiful! "

    # OS script:1861 IncestLables:42
    "*Laughs* No, I wish. Houses in Kredon are not that expensive.":
        "*Laughs* Thank you, sweetie."

    # OS script:1862 IncestLables:43
    "It's beautiful! I'm used to living in a flat, so this looks like a palace to me!":
        "We're used to living in a flat, so this'll be like living in a palace! "

    # OS script:1863 IncestLables:44
    "My husband and I bought it when I was pregnant with Dalia.":
        "Yes, it is a good home. My husband and I bought it when I was pregnant with Dalia."

    # OS script:1868 IncestLables:49
    "You first, [mc]!":
        "You first, Annie!"

    # OS script:1876 IncestLables:57
    "That's cool! I love rainy days!":
        "Oh, I remember now, too! Guess that's why I've always loved rainy days!"

    # OS 1764 script:1888 IncestLables:69
    "Did you paint that?!":
        "Do you still paint?"

    # OS 1765 script:1889 IncestLables:70
    "Yeah, I used to paint in my free time, but I haven't done anything in years.":
        "No, I haven't done anything in years."

    # OS script:1890
    # replaced by IncestLables:71

    # OS script:1894
    "*Laughs* And Penelope the preteen that was too \"cool\" to play with Dalia and me?":
        "*Laughs* And Penelope the preteen that was too \"cool\" to play with us younger kids?"

    # OS IncestLables:75 labelmod override
    "*Laughs* And Penelope the preteen that was too \"cool\" to play with her younger siblings?":
        "*Laughs* And Penelope the preteen that was too \"cool\" to play with us younger kids?"

    # OS script:1916 IncestLables:97
    "I wasn't expecting you to be so excited to meet [mc] again!":
        "I wasn't expecting you to be so excited to meet [mc] and Annie again!"

    # OS script:1928
    # replaced by IncestLables:109

    # OS script:1932 IncestLables:113
    "Oh, y-yeah, so excited! Hi [mc]!":
        "Oh, y-yeah, so excited! Hi Annie!"

    # OS IncestLables:117 labelmod override
    "So good to see you, sisters!":
        "So good to see you!"

    # OS script:1970 IncestLables:151
    "Oh, and you must be Annie! Nice to meet you too!":
        "Oh, and Annie! Nice to see you again!"

    # OS script:1972 IncestLables:153
    "Welcome to the family!":
        "Welcome to the family, you two!"

    # OS script:1983 IncestLables:164
    "Of course he doesn't mind!":
        "Of course they don't mind!"

    # OS script:2078 IncestLables:259
    "Annie, you must have gotten the wrong impression of my daughters...":
        "Still, I was hoping for us to have a warmer reunion..."

    # OS script:2080 IncestLables:261
    "Not at all! They both seem really nice!":
        "It's okay, Nancy! We have plenty of time to catch up in the days to come!"

    # OS script:2081 IncestLables:262
    "For tonight, I’d rather just unpack all my things and freshen up a bit. We have plenty of time to get to know each other in the days to come!":
        "For tonight, I’d rather just unpack all my things and freshen up a bit."

    # OS script:2083 IncestLables:264
    "You're so nice, Annie. Is there anything I can do for you?":
        "That's nice of you to say, sweetie. Is there anything I can do for you?"

    # OS script:2119 IncestLables:300
    "Well, since [mc] seems to remember where everything is already... Do you want a tour of the house, Annie?":
        "Well, since [mc] doesn't want any supper... Do you want something to eat, Annie?"

    # OS script:2124 IncestLables:305
    "Goodnight [mc]! Sweet dreams!":
        "Goodnight, bro! Sweet dreams!"

    # ========== END label mod "welcome_mod" ==========

    # OS script:2407
    "Annie, Penelope, and Dalia have been up for a while!":
        "Your sister, Penelope, and Dalia have been up for a while!"

    # OS script:2436
    "(Although, I think I'll wait a couple of weeks. I don't want [mc] and Annie to think I'm a promiscuous woman or anything...)":
        "(Although, I think I'll wait a couple of weeks. I don't want the twins to think I've become a promiscuous woman or anything...)"

    # OS script:2760
    "That's what I said, but she told us she wanted to take a tour of the neighborhood.":
        "That's what I said, but she told us she really wanted to revisit the neighborhood."

    # OS script:2762
    "Oh yeah, that sounds like Annie. I guess she already told you she also plays Eternum?":
        "Oh yeah, that sounds like my sister. I guess she already told you she also plays Eternum?"

    # OS script:2798
    "(Annie was always good at making friends.)":
        "(Like me, Annie was always good at making friends. Must run in our blood.)"

    # OS script:2799
    "(I guess I should let them walk to school on their own, since I don't wanna look like a jealous boyfriend or something.)":
        "(I guess I should let them walk to school on their own, since I don't wanna look like the cliche overprotective brother.)"

    # OS script:2826
    "Believe me, Kredon can seem like a very boring place until you’re able to discover it with someone that knows all the hotspots.":
        "Believe me, Kredon can seem like a very boring place unless you’re able to re-discover it with someone that knows all the hotspots."

    # OS script:2830
    "*Laughs* Like what? I thought you just got here yesterday.":
        "*Laughs* Like what? I thought you just got back yesterday."

    # OS script:2836
    "I know you're new around here, but you have no idea how lucky you are right now.":
        "I know you're basically new around here, but you have no idea how lucky you are right now."

    # OS script:2910
    "The lady said no, buddy.":
        "Hands off my sister, you jerk."

    # OS script:2934
    "The lady said no.":
        "Her brother. And she said no."

    # OS script:2952, also overwrites script4:4803, okay
    "Are you okay, Annie?":
        "Are you okay, sis?"

    # OS script:2996
    "Will you be alright, Annie?":
        "Will you be alright, sis?"

    # OS script:3006
    "And... thank you again for helping me out back there, [mc].":
        "And... thank you again for helping me out back there, bro."

    # OS script:5178
    "I don't know, it felt pretty special to me. I never had a nice, home-cooked meal when I was living with my dad.":
        "I don't know, it felt pretty special to me. Annie and I never really had a nice, home-cooked meal while we were living with our dad."

    # OS script:5200
    "Tomorrow you'll finally be connected to Eternum, [mc]! After waiting for so many years!":
        "Tomorrow you'll finally be connected to Eternum, bro! After waiting for so many years!"

    # OS script:5331 (a)
    "Goodnight [mc]!!":
        "Goodnight, bro!!"

    # OS script:5583 (n)
    "(I mean... If Dalia and Penelope never found out, then would it really be so bad? It’d be our little secret...)":
        "(I mean... If the girls never found out, then would it really be so bad? It’d be our little secret...)"

    # ========== START label mod "preeternum_mod" backup ==========
    # Full replacement label with some line/image rearrangements
    # Rewrote because since they lived together in the UK, MC should already know some basics from how often Annie plays
    # Below is original draft/backup if mod does not trigger.

    # OS script:6093
    "Let's go! We're already late!":
        "Let's go, bro! We're already late!"

    # OS script:6094
    # interferes with script:7111 (a), the cause of switching to label mod but now that Variant 2 exists dont feel like changing it anymore lol
    #"*Laughs* What are you wearing?":
    #    "*Laughs* Already got your Eternum E-Suit on, huh?",

    # OS script:6095
    "No time for questions! Come on!":
        "It's the Eternum E-Suit, dummy! Now, come on already!"

    # OS script:6099
    "But seriously, what are you wearing?":
        "You always play in your room, so I forgot about the E-sui—Oh crap, I don't have one yet!"

    # OS script:6101
    "Eternum's official E-Suit, of course!":
        "It should've been included with the game."

    # OS script:6102
    "Didn't you see all the stuff that was inside the game’s box??":
        "Did you look through everything in the box?"

    # OS script:6106
    "So... I have to wear that suit too?":
        "So... do I have to wear the entire thing?"

    # OS script:6115
    "Nah, I just wanted to show you how cool the suit looks.":
        "Nah, I just have it on so I can quickly jump in later."

    # OS script:6124
    "You can look if you want...":
        "You can look if you want, sis..."

    # OS script:6147
    "Sorry! Did that hurt?!":
        "Sorry, bro! Did that hurt?!"

    # OS script:6179, also overwrites script:6728, script4:6902, both okay
    "Annie?!":
        "Hey, sis?!"

    # ========== END label mod "preeternum_mod" backup ==========

    # OS script:6511
    "(Dammit, Annie didn't tell me about any of this...)":
        "(Dammit, sis didn't tell me about any of this...)"

    # OS script:6606
    "By the way, your outfit looks awesome!":
        "By the way, your outfit looks awesome, sis!"

    # OS script:6695
    "No, he's not! He's [mc]! He's tough!":
        "No, he's not! He's my brother! He's tough!"

    # OS script:6697
    "So this is the [mc] you're always talking about?":
        "So this is the twin brother you're always talking about?"

    # OS script:6712
    "That's the thing, [mc]!":
        "That's the thing, bro!"

    # OS script:6728
    # Overwritten by OS script:6179, okay
    # "Annie?!" -> "Hey, sis?!"

    # OS script:6810
    "Thank god I have you, Annie... I’d probably be lost in a ditch somewhere without you!":
        "Thank god I have you, sis... I’d probably be lost in a ditch somewhere without you!"

    # OS script:6942
    "Thanks, Annie!":
        "Thanks, sis!"

    # OS script:6982
    "Alright. Thank you Annie!":
        "Alright. Thanks again, sis!"

    # OS script:7130
    "(That's a bad idea...)":
        "(Nope, bad idea. She's my sister!)"

    # OS script:7142, also overwrites script:7172
    "*Laughs* Don't get lost or get yourself into much trouble, alright?":
        "*Laughs* Don't get lost or get yourself into much trouble, alright bro?"

    # OS script:7176
    "(Jeez, I've always tried to not think of Annie in \"that\" way because I don't want to ruin our friendship, but now...)":
        "(Jeez, I {i}really{/i} need to stop this... but...)"

    # OS script:7179
    "(She's got curves in all the right places...)":
        "(She's not the skinny kid she used to be... she's got curves in all the right places now...)"

    # OS script:7186
    "(Damn... I guess she’s not the skinny kid she used to be...)":
        "(Dammit... Stop looking at your sister, [mc]...)"

    # OS script:7977
    "Oh... Come on Annie, it doesn't matter!":
        "Oh... Come on sis, it doesn't matter!"

    # OS script:8016, also overwrites script:8040
    "*Laughs* You always know how to make me laugh.":
        "*Laughs* You always know how to make me laugh, bro."

    # OS script:8055
    "(Hehe, a little look won't hurt anyone...)":
        "(I guess a little look won't hurt anyone...)"

    # OS script:8102
    "Erm... Y-You're the best friend ever!":
        "Erm... Y-You're the best brother ever!"

    # OS script:8103
    "I'm glad you like it, Annie.":
        "I'm glad you like it, sis."

    # OS script:8224
    # BA/N: Disabled for seriousness
    #"No. You have much more to lose, Annie.":
    #    "No. You have much more to lose, sis.",

    # OS script:8467
    "Thank you so much for playing with me, [mc]. It means a lot.":
        "Thank you so much for playing with me, bro. It means a lot."

    # OS script:8468
    "The pleasure was all mine, Annie. Eternum is awesome. I’m so grateful I had you by my side.":
        "The pleasure was all mine, sis. Eternum is awesome. I’m so grateful I had you by my side."

    # -----------------------------------------

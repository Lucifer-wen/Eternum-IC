################################################################################
# Eternum-IC map  ·  group `sister_full`  ·  ch01
# Annie as sister - used by Full Incest (on top of `mom`)
# Format: see core/syntax.rpy
################################################################################

icmod map sister_full:

    # -----------------------------------------
    # aka the Full Incest map, is an add on to base map.
    # Annie as twin sister and Nancy’s child. Thus Dalia's Irish twin (triplet?) as well.
    # Annie has same last name as MC
    # Annie’s father and mother mentions converted to paternal grandparents
    #     MC's grandparents canonically exist in UK (script6:1392)
    # half sis map and only sis map based on this, if edits are made here check if they can be applied there too.
    # -----------------------------------------
    # Character Notes
    # Annie has been playing for 3 years (script:8183)
    # MC and Annie are closer so they use bro/sis more often
    # revert to names when being more serious
    # Annie and Penny call each other lil/big sis, Dalia is just sis
    # -----------------------------------------
    # AS script:0000 = Annie Sister map, RPY file:Line Number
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

    # BA/N: Want to mention "Grandparents" at some point in the intro, otherwise their appearance comes out of no where later on.
    # not sure where tho
    # LW/N: Sounds like a good Idea maybe with a new lable or adding to the intro lable.
    # BA/N: Added in the train scene

    # AS script:948
    "My name is [mc] [lastname]. I was born in the city of Kredon, a relatively small town on the west coast of the United States.":
        "My name is [mc] [lastname]. I was born into a family of six in the city of Kredon, a relatively small town on the west coast of the United States."

    # AS script:950
    "My mother left shortly after I was born and my dad was never around much because he was always so focused on his job.":
        "My mother always cared for me and my sisters, but my dad was never around much. He was always so focused on his job and never made time for our family. This basically left my mom as the only parent taking care of four young kids while still juggling school."

    # AS script:952
    "I know, I know, this all sounds pretty gloomy... but don't worry! This is not about to be one long sob story.":
        "He got custody of me and my twin sister, taking us with him to the UK while my mom stayed behind with our two older sisters. I know it sounds a bit bleak, but don't worry - this isn't a sob story."

    # AS script:957
    "He had to work to support us both. Heaven knows where I'd be without him.":
        "He had to work to support the three of us. Heaven knows where we'd be without him."

    # AS script:1046
    "(Annie is a close friend from my childhood.)":
        "(Annie is my younger twin sister.)"

    # BA/N: reworked next few lines to flesh out UK backstory and mention grandparents. Still a bit clunky ngl

    # AS script:1047
    "(When I moved from Kredon, she was my next-door neighbor and the first person I met, along with Chang.)":
        "(When we moved from Kredon, all we had were each other until we met Chang. He helped fill the gap of our missing family, but obviously couldn't be around us all the time.)"

    # AS script:1048
    "(We quickly bonded after discovering we both had something in common... the absence of our parents.)":
        "(We did have our grandparents on our dad's side living in the UK. They loved to pamper us when they could, but rarely were able to visit.)"

    # AS script:1049
    "(Her father was a traveling salesman and her mother was a flight attendant, so she almost never got to see the two of them.)":
        "(With our father always off working, it was pretty much just the two of us at home most of the time.)"

    # AS script:1050
    "(We were both lost... and lonely.)":
        "(In those chaotic and lonely times, we gave each other stability.)"

    # AS script:1051
    "(After finding a companion within each other, we’ve been inseparable ever since.)":
        "(As cliche as it may be for twins, we've naturally become inseparable ever since.)"

    # AS script:1053
    "(Because of how close we were, people always believed we were dating... but the truth is, we're just friends.)":
        "(Because of how close we were, people liked to joke that we would've make a great couple... but the truth is, we're just siblings.)"

    # AS script:1054
    "(I mean… she's cute, and we love spending time with each other, but I've never tried to make a move on her.)":
        "(. . .)"

    # AS script:1055 {inject}
    # Bonus Mod
    # Multi Mod
    # script:1055, same as original
    "(I could never do it.)":
        "(Well... she is cute... and we love spending time with each other...)" at script:1055 or script:1092:
            mc "(I mean, if–){nw=0.8}"

    # AS script:1056
    "(She'd probably freak out if I did.)":
        "(NO.{w=0.5} Stop it.{w=1} She'd probably freak out if I did.)"

    # AS script:1059
    "(It would be... weird for us. Yeah! That's the word. Weird.)":
        "(It would be... wrong. Very wrong! We're twin siblings after all.)"

    # AS script:1060
    "(It's just not the kind of relationship we have.)":
        "(Why am I even thinking about this!?)"

    # AS script:1076
    "I was saying that I spoke with Nancy.":
        "I was saying that I spoke with Mom."

    # AS script:1080
    "I can't wait to see her. I hope she recognizes me.":
        "I can't wait to see her. I hope she recognizes us."

    # AS script:1082
    "*Laughs* I'm sure she will.":
        "*Laughs* I'm sure she will. She is our mother after all."

    # AS script:1085
    # bypass added in skip_nancy_swap, edit down there if this line is changed
    "(Nancy used to be my babysitter in Kredon. Since my father was always working, I can recall more memories with her than with my dad.)":
        "(Our mother, Nancy, used to look after us and our sisters in Kredon. Since our father was always working, I can recall more memories with her than with him.)"

    # AS script:1086
    "(I used to spend the entire afternoon playing with Nancy and her daughter Dalia, but then we had to move and ended up losing touch.)":
        "(The two of us used to spend entire afternoons playing with Mom and our older sister Dalia, but then we had to move and ended up losing touch.)"

    # AS script:1088
    "(Living with them will be much cheaper than renting a student residence, and it’ll surely be nice to see Nancy and Dalia again.)":
        "(Living with them will be much cheaper than renting a student residence, and it'll surely be nice to see Mom, Dalia, and our oldest sister Penelope again.)"

    # AS script:1089
    "(Come to find out, she actually had 2 rooms available, so Annie will have a place to stay as well!)":
        "(Come to find out, she actually had our old rooms available!)"

    # AS script:1090
    "(She’s actually been the one who’s been coordinating with Nancy over the phone, even though they didn’t know each other beforehand.)":
        "(Annie’s actually been the one who’s been coordinating with Mom over the phone, I didn't have to do anything.)"

    # AS script:1093
    "Do you think she will like me?":
        "I'm really excited, do you think everything will go well?"

    # AS script:1095
    "Nancy? Of course!":
        "Don't worry sis, it'll be alright."

    # AS script:1096
    "Don't worry about it, Annie. I haven't seen her in over 10 years, so it’ll probably feel like I’m meeting her for the first time too!":
        "And anyways, it's not like it's a stranger we're meeting, it's our family."

    # AS script:1112
    "What's the first thing you're going to do when we get to our new home?":
        "What's the first thing you're going to do when we get to our old home?"

    # AS script:1157
    "You should go to sleep too, Annie. We have to wake up early tomorrow.":
        "You should go to sleep too, sis. We have to wake up early tomorrow."

    # AS script:1179
    "You're nothing but a big ball of envy because your best friend can play Eternum and you can't since you didn't save any money.":
        "You're nothing but a big ball of envy because your dear sister and bestie can play Eternum and you can't since you didn't save any money."

    # AS script:1184
    "B-Best friend?":
        "B-Bestie?"

    # AS script:1220
    "But that doesn't mean you aren’t also my best friend, Annie!":
        "But that doesn't mean you aren’t also my best friend, Annie! And my precious twin sister!"

    # AS script:1241
    "We've been through too much together, Annie.":
        "We've literally been together since birth, sis."

    # AS script:1254
    "You're my best... male friend!":
        "You're my best... male friend! Basically my brother!"

    # AS script:1262
    "Ahh, it's a deal, my friend!":
        "Ahh, it's a deal, bro!"

    # AS script:1339
    "Hello everyone! Annie is here!":
        "Hello everyone! Annie is back!"

    # AS script:1344
    "I know you're excited Annie, but I'd appreciate it if you could at least carry your hand baggage!":
        "I know you're excited sis, but I'd appreciate it if you could at least carry your hand baggage!"

    # AS script:1347
    "It's just that I'm excited to discover the town where you grew up!":
        "It's just that I'm excited to be in our hometown again!"

    # AS script:1348
    "Well, I left this place when I was 8, so I don’t really remember anything.":
        "Well, I understand, but we left this place when we were 8, so I don't really remember anything."

    # AS script:1363
    "I’ve never had a chance to come back ‘til now, so I'm excited to relive all my childhood memories!":
        "We’ve never had a chance to come back ‘til now, so I'm excited to relive all our childhood memories!"

    # AS script:1354
    "Anyway, do you know where Nancy is?":
        "Anyway, do you know where Mom is?"

    # AS script:1757
    "Mission failed, [mc]...":
        "Mission failed, bro..."

    # AS script:1762
    "You must be Annie!":
        "Annie! My precious little girl!"

    # AS script:1763 (n)
    "Is that right?!":
        "I missed you so much!"

    # AS script:1764 (a) {specific}
    # Excludes other lines
    # Bonus Mod
    # Multi Mod
    "Y-Yeah.":
        "Y-Yeah, me too." at script:1764 or script:1807 or script:1765

    # AS script:1765
    "You're even cuter than I imagined! Your voice matches your appearance so much!":
        "You're even cuter than when I last saw you. You've grown so much!"

    # AS script:1766 (a)
    "T-Thank you, miss.":
        "T-Thank you, Mom."

    # AS script:1767
    "It’s me, Nancy! Even though we’ve only been speaking on the phone for the past few days, I feel like we’ve been becoming good friends already! Isn't that right, Annie?":
        "God, you can't imagine how much I missed my little twins!"

    # AS script:1769 (a)
    "Definitely! I’d say we’ve been hitting it off pretty well!":
        "We missed you too, Mom..."

    # AS script:1770 (a)
    "It's so nice to finally meet you!":
        "It's so nice to finally see you again!"

    # AS script:1775
    "I've prepared a room for each of you, though I must warn you – don't expect anything fancy. The bedrooms are pretty small.":
        "I've prepared your old rooms for each of you, though I must warn you – don't expect anything fancy."

    # AS script:1777 (a)
    "No worries, miss! I'm sure it'll be more than enough!":
        "No worries, Mom! I'm sure it'll be more than enough!"

    # AS script:1779
    "I hope so! And please, just call me Nancy!":
        "I hope so!"

    # AS script:1781
    "Okay! Thank you, Nancy!":
        "If our rooms didn't shrink since last time, it'll be alright."

    # AS script:1783
    "Have you ever been to the USA before, Annie?":
        "*Laughs* Well, you two are also much bigger now. Do you remember your time in the USA, Annie?"

    # AS script:1785
    "Never! But I’ve always wanted to visit. [mc] has always spoken very well of his time in Kredon.":
        "Kind of, but it's been so many years."

    # AS script:1786
    "And of his babysitter!":
        "But I do remember all the fun we had playing together!"

    # AS script:1790
    "Yeah, since my Dad was constantly working, I've always said you were like a parent to me.":
        "Of course! How could we forget those times?"

    # BA/N: flow of the next 2 lines still could use improvement

    # AS script:1793
    "Now I work in a laboratory, but back then I was still finishing my thesis. Thankfully [mc]'s father came along and offered me the babysitting gig.":
        "After you left, I was able to finish my thesis."

    # AS script:1794
    "It was not only well-paid, but also allowed me the flexibility to take care of my daughters at the same time. And for me, being a single mother, that was essential.":
        "Thanks to that, I work in laboratory now. It pays pretty well."

    # AS script:1796
    "You have 2 daughters, right?":
        "That's great! So how are our sisters doing?"

    # AS script:1798
    "Yes, Dalia and Penelope. Penny was a little older when I was [mc]'s nanny, so she used to play on her own, but Dalia got very close to him!":
        "They're doing well, they've grown up wonderfully like you."

    # AS script:1800
    "*Laughs* I remember she was always stealing my games!":
        "*Chuckles* That's good to hear!"

    # AS script:1802
    "But then, after my daughters grew up, I was able to start a better job within a local company.":
        "Yes... in the beginning I worked a lower-paying job but now that those two are older, I was able to start a better job within a local company."

    # AS script:1807
    "Ahh, aren't you cute!":
        "Ahh, thank you, honey!"

    # AS script:1821
    "Alright then! Let's go to the car! Dalia and Penelope are dying to see you again!":
        "Alright then! Let's go to the car! Dalia and Penelope are dying to see you two again!"

    # ========== START label mod "welcome_mod" ==========
    # line numbers for both files

    # AS script:1843 IncestLables:24
    "(Each day I would spend the afternoon playing with her and Dalia. We had dinner every night at eight, and then Nancy drove me home once it got late.)":
        "(My afternoons were spent playing with Mom, Dalia, and Annie. We had dinner every night at eight, and then went to bed.)"

    # AS script:1845 IncestLables:26
    "(She would always call me on my birthday, but... aside from that, I never reached out. I have to make it up to her somehow.)":
        "(Mom would always call us on our birthday, but... aside from that, I never reached out. I have to make it up to her somehow.)"

    # AS script:1858 (a)
    # replaced by IncestLables:39

    # AS script:1859 IncestLables:40
    "Do you like it, Annie?":
        "Do you remember it, Annie?"

    # AS script:1860 IncestLables:41
    "This place looks awesome! Are you rich?!":
        "Yes, this place looks just like I remember! It's so beautiful! "

    # AS script:1861 IncestLables:42
    "*Laughs* No, I wish. Houses in Kredon are not that expensive.":
        "*Laughs* That's nice, it never felt whole without you two."

    # AS script:1862 IncestLables:43
    "It's beautiful! I'm used to living in a flat, so this looks like a palace to me!":
        "We're used to living in a flat now, so this'll be like living in a palace again! "

    # AS script:1863 IncestLables:44
    "My husband and I bought it when I was pregnant with Dalia.":
        "Yes, it is a good home."

    # AS script:1864 IncestLables:45
    "Although he left before she was born, so I was left paying the mortgage all by myself...":
        "It's served us well the past years."

    # AS script:1865 IncestLables:46
    "*Clears throat* But that's a story for another day!":
        "*Clears throat* Let's not get sentimental..."

    # AS script:1868 IncestLables:49
    "You first, [mc]!":
        "You first, Annie!"

    # AS script:1876 IncestLables:57
    "That's cool! I love rainy days!":
        "Oh, I remember now, too! Guess that's why I've always loved rainy days!"

    # AS 1764 script:1888 IncestLables:69
    "Did you paint that?!":
        "Do you still paint?"

    # AS 1765 script:1889 IncestLables:70
    "Yeah, I used to paint in my free time, but I haven't done anything in years.":
        "No, I haven't done anything in years."

    # AS script:1890
    # replaced by IncestLables:71

    # AS script:1894
    # replaced by IncestLables:75

    # AS script:1916 IncestLables:97
    "I wasn't expecting you to be so excited to meet [mc] again!":
        "I wasn't expecting you to be so excited to meet your brother and sister again!"

    # AS script:1928
    # replaced by IncestLables:109

    # AS script:1932 IncestLables:113
    "Oh, y-yeah, so excited! Hi [mc]!":
        "Oh, y-yeah, so excited! Hi Annie!"

    # AS script:1936
    # replaced by IncestLables:117

    # AS script:1962 IncestLables:143
    "Both of those things can wait! You didn't even welcome [mc] and Annie properly!":
        "Both of those things can wait! You didn't even welcome your brother and sister properly!"

    # AS script:1963 IncestLables:144
    "They're gonna live with us for a whole year. You know that, right?":
        "We haven't seen them in ten years, you know!"

    # AS script:1967 IncestLables:148
    "[mc]! I can't wait to properly meet you!":
        "Hey [mc], I can't wait to hear all about what happened to you and Annie!"

    # AS script:1970 IncestLables:151
    "Oh, and you must be Annie! Nice to meet you too!":
        "Oh, and Annie! Nice to see you again!"

    # AS script:1972 IncestLables:153
    "Welcome to the family!":
        "Welcome back, you two!"

    # AS script:1973 IncestLables:154
    "By the way, I love your haircut!":
        "By the way, I love your haircut, sis!"

    # AS script:1983 IncestLables:164
    "Of course he doesn't mind!":
        "Of course they don't mind!"

    # AS script:2078 IncestLables:259
    "Annie, you must have gotten the wrong impression of my daughters...":
        "Still, I was hoping for a warmer family reunion after so much time apart..."

    # AS script:2080 IncestLables:261
    "Not at all! They both seem really nice!":
        "It's okay, Mom! We have plenty of time to catch up in the days to come!"

    # AS script:2081 IncestLables:262
    "For tonight, I’d rather just unpack all my things and freshen up a bit. We have plenty of time to get to know each other in the days to come!":
        "For tonight, I’d rather just unpack all my things and freshen up a bit."

    # AS script:2083 IncestLables:264
    "You're so nice, Annie. Is there anything I can do for you?":
        "That's nice of you to say, honey. Is there anything I can do for you?"

    # AS script:2115 IncestLables:296
    "Your room will be on the second floor—the last one on the right.":
        "Do you remember the way to your old room?"

    # AS script:2116 IncestLables:297
    "Ah, I remember that room! It was the one with a lot of natural light.":
        "I think so. Second floor, last one on the right, right? The one with a lot of natural light.{w} (Hey, that rhymed!)"

    # AS script:2119 IncestLables:300
    "Well, since [mc] seems to remember where everything is already... Do you want a tour of the house, Annie?":
        "Well, since [mc] doesn't want any supper... Do you want something to eat, Annie?"

    # AS script:2124 IncestLables:305
    "Goodnight [mc]! Sweet dreams!":
        "Goodnight, bro! Sweet dreams!"

    # ========== END label mod "welcome_mod" ==========

    # AS script:2407
    "Annie, Penelope, and Dalia have been up for a while!":
        "Your sisters have been up for a while!"

    # AS script:2436
    "(Although, I think I'll wait a couple of weeks. I don't want [mc] and Annie to think I'm a promiscuous woman or anything...)":
        "(Although, I think I'll wait a couple of weeks. I don't want [mc] and Annie to think I've become a promiscuous woman or anything...)"

    # AS script:2760
    "That's what I said, but she told us she wanted to take a tour of the neighborhood.":
        "That's what I said, but she told us she really wanted to revisit the neighborhood."

    # AS script:2762
    "Oh yeah, that sounds like Annie. I guess she already told you she also plays Eternum?":
        "Oh yeah, that sounds like sis. I guess she already told you she also plays Eternum?"

    # AS script:2798
    "(Annie was always good at making friends.)":
        "(Like me, Annie was always good at making friends. Must run in our blood.)"

    # AS script:2799
    "(I guess I should let them walk to school on their own, since I don't wanna look like a jealous boyfriend or something.)":
        "(I guess I should let them walk to school on their own, since I don't wanna look like the cliche overprotective brother.)"

    # AS script:2826
    "Believe me, Kredon can seem like a very boring place until you’re able to discover it with someone that knows all the hotspots.":
        "Believe me, Kredon can seem like a very boring place unless you’re able to re-discover it with someone that knows all the hotspots."

    # AS script:2830
    "*Laughs* Like what? I thought you just got here yesterday.":
        "*Laughs* Like what? I thought you just got back yesterday."

    # AS script:2836
    "I know you're new around here, but you have no idea how lucky you are right now.":
        "I know you're basically new around here, but you have no idea how lucky you are right now."

    # AS script:2910
    "The lady said no, buddy.":
        "Hands off my sister, you jerk."

    # AS script:2934
    "The lady said no.":
        "Her brother. And she said no."

    # AS script:2952, also overwrites script4:4803, okay
    "Are you okay, Annie?":
        "Are you okay, sis?"

    # AS script:2996
    "Will you be alright, Annie?":
        "Will you be alright, sis?"

    # AS script:3006
    "And... thank you again for helping me out back there, [mc].":
        "And... thank you again for helping me out back there, bro."

    # AS script:5178
    "I don't know, it felt pretty special to me. I never had a nice, home-cooked meal when I was living with my dad.":
        "I don't know, it felt pretty special to me. Annie and I never really had a nice, home-cooked meal while we were living with Dad."

    # AS script:5200
    "Tomorrow you'll finally be connected to Eternum, [mc]! After waiting for so many years!":
        "Tomorrow you'll finally be connected to Eternum, bro! After waiting for so many years!"

    # AS script:5207
    "We’re only missing Nancy and Penelope, then our group would be complete!":
        "We’re only missing Mom and Penelope, then our whole family would be complete!"

    # AS script:5209 (p)
    "*Laughs* I wouldn't count on it, Annie, sorry.":
        "*Laughs* I wouldn't count on it, lil sis, sorry."

    # AS script:5308 (p)
    "Nah, don't worry Annie, it's my turn today. But thank you!":
        "Nah, don't worry, lil sis, it's my turn today. But thank you!"

    # AS script:5331 (a)
    "Goodnight [mc]!!":
        "Goodnight, bro!!"

    # AS script:5479
    "(Looking at hot pics of Penelope, yeah, great idea, [mc]. Way to not have even more fantasies of all these girls around me...)":
        "(Looking at hot pics of Penelope, yeah, great idea, [mc]. Way to not have even more fantasies of all the girls in your family...)"

    # AS script:5583 (n) {inject}
    # Bonus Mod
    # Multi Mod
    "(I mean... If Dalia and Penelope never found out, then would it really be so bad? It’d be our little secret...)":
        "(I mean... If the girls never found out, then would it really be so bad...?)" at script:5583 or script:5649 or script:5584:
            show ale 31
            n "(What am I thinking?! Of course it would be! He’s my son...)" with dis06

    # base map label mod lines explaining MC, Annie, and Dalia's close age here
    # REPLACED BY INJECTION, below

    # AS script:6047 {inject} (replaces labelmod)
    # Bonus Mod
    # Multi Mod
    "Yeah, we've known each other since we were little.":
        "Yeah, we were separated as kids when our parents divorced." at script:6047 or script:6115 or script:6048:
            show ale 74
            x "Now that I think about, Dalia did mention having younger siblings before." with dis
            x "How are you in the same class as us?"
            show ale 75
            mc "*Chuckles* I was actually born later that same year, close enough for us to be in the same grade."
            mc "The other younger sibling is my twin sister, so she’s also in our grade."
            mc "She’s in a different class though."
            show ale 78
            x "Oh, wow. That’s quite the family." with dis

    # AS script:6049 use with inject
    "Probably the only two people in this class that are actually worth talking to.":
        "Well, you and Dalia are probably the only people in this class that are actually worth talking to."

    # ========== START label mod "preeternum_mod" backup ==========
    # Full replacement label with some line/image rearrangements
    # Rewrote because since they lived together in the UK, MC should already know some basics from how often Annie plays
    # Below is original draft/backup if mod does not trigger.

    # AS script:6093
    "Let's go! We're already late!":
        "Let's go, bro! We're already late!"

    # AS script:6094
    # interferes with script:7111 (a), the cause of switching to label mod but now that Variant 2 exists dont feel like changing it anymore lol
    #"*Laughs* What are you wearing?":
    #    "*Laughs* Already got your Eternum E-Suit on, huh?",

    # AS script:6095
    "No time for questions! Come on!":
        "It's the Eternum E-Suit, dummy! Now, come on already!"

    # AS script:6099
    "But seriously, what are you wearing?":
        "You always play in your room, so I forgot about the E-sui—Oh crap, I don't have one yet!"

    # AS script:6101
    "Eternum's official E-Suit, of course!":
        "It should've been included with the game."

    # AS script:6102
    "Didn't you see all the stuff that was inside the game’s box??":
        "Did you look through everything in the box?"

    # AS script:6106
    "So... I have to wear that suit too?":
        "So... do I have to wear the entire thing?"

    # AS script:6115
    "Nah, I just wanted to show you how cool the suit looks.":
        "Nah, I just have it on so I can quickly jump in later."

    # AS script:6124
    "You can look if you want...":
        "You can look if you want, sis..."

    # AS script:6147
    "Sorry! Did that hurt?!":
        "Sorry, bro! Did that hurt?!"

    # AS script:6179, also overwrites script:6728, script4:6902, both okay
    "Annie?!":
        "Hey, sis?!"

    # ========== END label mod "preeternum_mod" backup ==========

    # AS script:6511
    #"(Dammit, Annie didn't tell me about any of this...)":
    #    "(Dammit, sis didn't tell me about any of this...)",

    # AS script:6606
    "By the way, your outfit looks awesome!":
        "By the way, your outfit looks awesome, sis!"

    # AS script:6695
    "No, he's not! He's [mc]! He's tough!":
        "No, he's not! He's my brother! He's tough!"

    # AS script:6697
    "So this is the [mc] you're always talking about?":
        "So this is the twin brother you're always talking about?"

    # AS script:6712
    "That's the thing, [mc]!":
        "That's the thing, bro!"

    # AS script:6728
    # Overwritten by AS script:6179, okay
    # "Annie?!" -> "Hey, sis?!"

    # AS script:6810
    "Thank god I have you, Annie... I’d probably be lost in a ditch somewhere without you!":
        "Thank god I have you, sis... I’d probably be lost in a ditch somewhere without you!"

    # AS script:6942
    "Thanks, Annie!":
        "Thanks, sis!"

    # AS script:6982
    "Alright. Thank you Annie!":
        "Alright. Thanks again, sis!"

    # AS script:7130
    "(That's a bad idea...)":
        "(Nope, bad idea. She's my sister!)"

    # AS script:7142, also overwrites script:7172
    "*Laughs* Don't get lost or get yourself into much trouble, alright?":
        "*Laughs* Don't get lost or get yourself into much trouble, alright bro?"

    # AS script:7176
    "(Jeez, I've always tried to not think of Annie in \"that\" way because I don't want to ruin our friendship, but now...)":
        "(Jeez, I {i}really{/i} need to stop this... but...)"

    # AS script:7179
    "(She's got curves in all the right places...)":
        "(She's not the skinny kid she used to be... she's got curves in all the right places now...)"

    # AS script:7186
    "(Damn... I guess she’s not the skinny kid she used to be...)":
        "(Dammit... Stop looking at your sister, [mc]...)"

    # AS script:7977
    "Oh... Come on Annie, it doesn't matter!":
        "Oh... Come on sis, it doesn't matter!"

    # AS script:8016, also overwrites script:8040
    "*Laughs* You always know how to make me laugh.":
        "*Laughs* You always know how to make me laugh, bro."

    # AS script:8055
    "(Hehe, a little look won't hurt anyone...)":
        "(I guess a little look won't hurt anyone...)"

    # AS script:8102
    "Erm... Y-You're the best friend ever!":
        "Erm... Y-You're the best brother ever!"

    # AS script:8103
    "I'm glad you like it, Annie.":
        "I'm glad you like it, sis."

    # AS script:8224
    # BA/N: Disabled for seriousness
    #"No. You have much more to lose, Annie.":
    #    "No. You have much more to lose, sis.",

    # AS script:8467
    "Thank you so much for playing with me, [mc]. It means a lot.":
        "Thank you so much for playing with me, bro. It means a lot."

    # AS script:8468
    "The pleasure was all mine, Annie. Eternum is awesome. I’m so grateful I had you by my side.":
        "The pleasure was all mine, sis. Eternum is awesome. I’m so grateful I had you by my side."

    # AS script:8525 (p)
    "You know, I'm not gonna lie, when Mom told me that you and Annie were gonna live with us for a while, I got a little annoyed.":
        "You know, I'm not gonna lie, when Mom told me that you and Annie were gonna come back for a while, I wasn't sure what to feel. Ten years apart is a long time after all."

    # AS script:8526 (p)
    "But hey, I’m glad to say I was wrong. Both of you breathe so much life into this house. It almost feels like you've always lived here.":
        "But hey, I’m glad to say I was wrong. Both of you breathe so much life into this house. It almost feels like you never left."

    # -----------------------------------------

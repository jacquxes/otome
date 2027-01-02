## Maps ##

label ginza_large:

    $ ginza_visited = True
    call screen ginza_large
    pause

label ginza_small:

    $ ginza_visited = True
    call screen ginza_small
    pause

label asakusa_large:
        
    call screen asakusa_large
    pause

label asakusa_small:
        
    call screen asakusa_small
    pause

label reset_daily_visits:
    python:
        for c in visited_today:
            visited_today[c] = False
        cafe_menu = []
    return

## Day Change ##

## Morning Sequence ##

label next_morning:

    # Reset daily visit flags and clear today's menu
    call reset_daily_visits
    $ update_cafe_customers()

    # Day change
    $ totaldays -= 1
    $ dayofweeknumber += 1
    $ timeslot = 2
    $ maachan_tonight = False

    # Check for weekend
    if dayofweeknumber == 8:
        $ dayofweeknumber = 1
    elif dayofweeknumber == 6:
        jump weekend_saturday
    elif dayofweeknumber == 7:
        jump weekend_sunday

    scene bg cafeleft with fade
    play music "<from 1 to 79.5>spring.mp3" loop if_changed
    if tutorial_mode == True:
        # $ first_encounter.append("musician")
        # $ first_encounter.append("doctor")
        show table_left zorder 2.0:
            xalign 1.0 yalign 1.0 zoom 0.5
        show kirako pout with moveinright
        kirako "Bless me, I forgot to give you this yesterday."
        naomi sleepy "Good morning."
        show kirako happy
        kirako "Here's a map to help you find your way around the city."
        image map = "images/cafe/map.webp"
        show map zorder 3.0:
            xpos 0.4 ypos 0.5 zpos 0 zoom 0.25
            easein 1.0 ypos 0.6 zpos 800
        show kirako pout
        kirako "Going somewhere or working at the cafe will take up half your day, so plan your time wisely!"
        naomi happy "I'll do that! Thank you, Miss Kirako!"
        hide map with moveoutbottom
        $ inventory.update({"map":["A map of the city."]})
        $ tag_starting_places()
        show kirako happy
        kirako "Have a fun day!"
        hide kirako with moveoutright
        $ tutorial_mode = False
        menu:
            naomi thinking "What shall I do this morning?"
            "Try new recipe" if kitchen_open():
                jump kitchen_start
            "Work a shift":
                jump work_cafe_shift
            "Go out":
                stop music fadeout 3
                jump asakusa_small
    if doctor_dream == True:
        $ doctor_dream = False
        show cat eyeroll
        naomi sleepy "What a strange dream."
        show cat neutral
        cat "What dream?"
        naomi troubled "I felt like I was waking from sleep."
        naomi thinking "Someone was holding my hand..."
        $ write_memory("Dreamt I was waking from sleep. Someone was holding my hand.")
        cat "Who?"
        naomi thinking "(That warmth...)"
        naomi blush "[doctor_name]..."
        show cat happy
        cat "You could ask him about it."
        naomi surprised "And let him know I was dreaming about him?"
        naomi blush "I'll die of embarassment!"
        show cat neutral
        cat "It might change things."
        hide cat with moveoutbottom
        naomi troubled "Change things?"
        #naomi pain "Anyway..."
    if musician_dream == True:
        $ musician_dream = False
        show cat neutral
        naomi sleepy "I dreamt someone was playing. Right beside me."
        naomi blush "...It sounded like Hideo."
        show cat happy
        cat "Meow."
        hide cat with moveoutbottom
    if totaldays == 0:
        call last_day_breakfast
        # The goodbyes decide who she spends the evening with. She only chooses
        # if she has 6 points or more (stage 4) with both
        call last_day_goodbyes
        if story_flags["last_evening"] == "merchant":
            jump merchant_last_evening
        if encounters["musician"] > 10:
            # His concert was last night (the 30th). It's only tonight if he stays
            # the cellist and gave his answer too late for that
            if flag("musician_stays_cellist") and not flag("musician_cafe_show_seen"):
                naomi thinking "We need to get ready for Hideo's performance tonight."
                naomi happy "It'll be a full house, I'm sure."
                jump musician_12
            jump musician_last_evening
        # He's already said yes to the orchestra, but hasn't been able to tell her
        if encounters["musician"] == 10 and not merchant_ending:
            call musician_9b_last_day
            jump musician_12
        # She finished neither story: the Kirako endings (script_06_kirako.rpy)
        jump kirako_last_evening
    if musician_cafe_night_today():
        naomi happy "It's Wednesday. The cafe night's tonight!"
    if musician_concert_today():
        naomi thinking "We need to get ready for Hideo's performance tonight."
        if flag("musician_stays_cellist"):
            naomi happy "It'll be a full house, I'm sure."
        else:
            naomi thinking "(I wonder how many will come.)"
    # Hideo's show was on the 20th, and she never got as far as his invitation
    $ musician_paper_today = musician_show_missed_today()
    if musician_paper_today:
        $ set_flag("musician_paper_seen")
        show table_left zorder 2.0:
            xalign 1.0 yalign 1.0 zoom 0.5
        show kirako happy with moveinright
        kirako "I kept the paper for you, dear. That boy's in it."
        naomi surprised "Hideo?"
        kirako "'A triumph at the Imperial Theatre.' That was the twentieth."
        show kirako pout
        kirako "They've spelled his name wrong."
        hide kirako with moveoutright
        hide table_left with dissolve
        naomi troubled "(I didn't even know it was that night.)"
        naomi thinking "(I should go and see him at the theatre.)"
    # Hideo's last chance: after today he says yes to the orchestra
    if musician_last_chance_today():
        $ set_flag("musician_last_chance")
        $ story_flags["musician_last_chance_day"] = totaldays
        show table_left zorder 2.0:
            xalign 1.0 yalign 1.0 zoom 0.5
        show kirako happy with moveinright
        kirako "Hideo came by last night, dear. You'd gone up to bed."
        naomi surprised "Did he say anything?"
        show kirako pout
        kirako "He asked if you'd be at the theatre today."
        kirako "He's giving them his answer this afternoon."
        hide kirako with moveoutright
        hide table_left with dissolve
        naomi thinking "(He's still waiting for me.)"
    # Not on a morning with a message about Hideo
    elif kirako_story_due("morning") and not musician_paper_today:
        call kirako_basket
    menu:
        naomi sleepy "It's morning. What shall I do today?"        
        "Try new recipe" if kitchen_open():
            jump kitchen_start
        "Work a shift":
            jump work_cafe_shift
        "Go out":
            stop music fadeout 3
            jump asakusa_small

# ============================================
# THE LAST DAY, WEDNESDAY THE 31ST
# ============================================
# Called first thing from next_morning. The cafe's closed: breakfast with Kirako.
# The afternoon is last_day_goodbyes
label last_day_breakfast:
    # Naomi on her own first. next_morning has already shown bg cafeleft,
    # where she woke up in the opening
    naomi sleepy "(The thirty-first.)"
    naomi thinking "(The last square on the calendar.)"
    naomi relieved "(A month ago, I woke up right here.)"
    naomi troubled "(I still don't know what I was doing before that.)"
    naomi relieved "(But I know where every cup goes.)"
    naomi surprised "(...Something smells sweet.)"
    # Over to the tables, where Kirako is waiting
    scene bg caferight_empty
    show cafetableright zorder 3.0
    show kirako happy
    show expression "images/cafe/Cake.webp" as breakfast_cake zorder 3.0:
        xalign 0.5 ypos 0.7 zoom 0.5
    with pushleft
    naomi sleepy "Good morning... Is that cake?"
    kirako "Breakfast, dear."
    naomi smirk "Cake for breakfast?"
    show kirako wink
    kirako "It's your last day. Who's going to stop us?"

    # Hideo's concert was last night
    if story_flags.get("musician_cafe_show_day") == 1:
        show kirako pout
        if flag("musician_stays_cellist"):
            kirako "I'm still finding hairpins under the tables."
        else:
            kirako "I've had that boy's tune in my head all night."
            show kirako happy
            kirako "I didn't mind it."

    naomi thinking "I'll get my apron."
    show kirako pout
    # Hideo only gave the orchestra his answer on the 30th or 31st:
    # his cello concert is tonight (see next_morning)
    if ((encounters["musician"] > 10 and flag("musician_stays_cellist")
            and not flag("musician_cafe_show_seen"))
            or (encounters["musician"] == 10 and not merchant_ending)):
        kirako "You'll do no such thing. We're not opening until this evening."
    else:
        kirako "You'll do no such thing. We're not opening today."
    show kirako happy
    kirako "I told everyone. If they want to see you, they can come by this afternoon."
    naomi blush "...You told everyone?"
    show kirako wink
    kirako "Only everyone."

    # The cafe
    naomi troubled "And the cafe? You said we might have to close."
    if flag("merchant_sold_recipe"):
        show kirako happy
        kirako "The rent's paid, dear. I keep checking that it's still paid."
    elif flag("merchant_father_approved"):
        show kirako pout
        kirako "Three months to prove ourselves, that president said."
        show kirako happy
        kirako "I've kept this place open on less."
    else:
        show kirako pout
        kirako "I'm doing the sums tonight."
        show kirako happy
        if cafe_health >= CAFE_BUSY:
            kirako "I'm not scared of them this time."
        else:
            # As in the opening
            kirako "But what can you do! Eat your cake."

    # Home
    show kirako pout
    kirako "Hana-chan will be wanting you back."
    naomi troubled "Home..."
    naomi thinking "(The door. The street. I can't picture any of it.)"
    kirako "Did you say something, dear?"
    naomi relieved "It's good cake."

    # Maachan slips out, like the day of the accident
    show cat neutral zorder 4.0:
        xpos 1.0
    with moveinright
    cat "Meow."
    # The same fright as in doctor_0
    show cat scared:
        xpos 1.0
    play sound "<from 1 to 2>cat_yowl.mp3"
    cat "Mew!"
    show cat scared:
        xpos 1.0
        easein 0.5 xpos 2.5 ypos 0.5 zoom 2.5 blur 10.0
    naomi surprised "Maachan!"
    hide cat
    show bg caferight_empty as bg_copy at atl_dizzy
    if persistent.haptics_enabled:
        $ renpy.vibrate(0.5)
    naomi pain "Unngh!" with vpunch
    naomi pain "(Why is my heart pounding?)"
    show kirako happy
    kirako "It's all right, dear. Maachan always comes back."
    image kirako glitched2:
        glitch("kirako happy")
        pause 0.1
        glitch("kirako happy",offset=60,randomkey=None)
        pause 0.1
        glitch("kirako happy")
        pause 0.1
        "kirako happy"
    show kirako glitched2
    kirako "You don't have to chase anymore."
    $ write_memory("Maachan ran out, and my heart wouldn't stop pounding. 'You don't have to chase anymore.' Did Kirako really say that?")
    naomi surprised "...Anymore?"
    show kirako pout
    kirako "Hm? Finish your cake, dear."
    # last_day_goodbyes fades straight to the afternoon, at the same tables
    return

# After breakfast: the goodbyes. Who she spends the evening with is decided
# first, because he doesn't come by to say goodbye. next_morning reads
# story_flags["last_evening"]: "musician", "merchant" or None
label last_day_goodbyes:
    $ timeslot = 1
    scene bg caferight_empty
    show cafetableright zorder 3.0
    show kirako happy
    customer "The sign says closed."
    naomi happy "It is. Come in."
    show bg caferight_base with dissolve
    customer "We brought you a cake."
    show kirako pout
    kirako "You brought cake to a cafe?"
    show kirako happy
    kirako "...What kind?"
    customer "Strawberry."
    show kirako wink
    kirako "Then you may stay."
    hide kirako with moveoutleft
    customer "Who's going to remember how I take my tea now?"
    naomi happy "Strong, with two sugars."
    customer "...You see?"
    naomi blush "..."

    # They say goodbye and leave
    customer "Take care of yourself, miss."
    customer "Don't forget us, will you?"
    naomi happy "I won't. Thank you for coming!"
    window hide
    show bg caferight_empty with Dissolve(2.0)
    pause
    naomi thinking "(It's so quiet now.)"
    naomi relieved "(I've wiped these tables so many times.)"
    naomi troubled "(...I don't want to forget this, too.)"
    show kirako pout with dissolve
    kirako "Oh darling, you'll be missed."
    # Kirako looks back on Naomi's month. Every player sees this, so it
    # doesn't say whether the cafe is doing well
    kirako "On your first day, I told you we might have to close."
    kirako "You couldn't even remember why you were here. And you asked if you could help."
    naomi blush "You told me not to worry about it."
    show kirako wink
    kirako "And did you listen?"
    naomi blush "...No."
    show kirako pout
    kirako "You only had a month, dear. You could have spent it seeing the city."
    show kirako happy
    kirako "You spent it trying to save my cafe."
    naomi relieved "I only did what I could."
    kirako "You did your best, for a place that wasn't even yours."
    naomi thinking "...It felt like mine."
    # Why she ran after Maachan, in the real world
    kirako "That's who you are, Naomi. You can't walk past a thing that needs looking after."
    naomi blush "..."
    naomi relieved "You looked after me first, Kirako."
    # She has said this before, to the real Kirako. Every player sees this, so
    # who she is and her name wait for kirako_ending_irl
    # kirako glitched2 is in last_day_breakfast
    show kirako glitched2
    pause 0.8
    $ day_display = False
    scene black with Pixellate(2.0, 5)
    show text "{color=#ffffff}A door, half open. The smell of cake.{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}Something soft brushes past my ankles.{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}'You don't have to do this for me, dear.'{/color}":
        xalign 0.7 yalign 0.4
    with dissolve
    pause
    show text "{color=#ffffff}You looked after me first.{/color}":
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    # The promise she hasn't kept yet. It comes back in kirako_ending_irl
    show text "{color=#ffffff}I'll bring Maachan back before tea.{/color}":
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    hide text with dissolve
    # Back at the cafe
    $ day_display = True
    scene bg caferight_empty
    show cafetableright zorder 3.0
    show kirako pout
    with Fade(0.5, 0.0, 1.0)
    naomi surprised "(...I've said that before.)"
    kirako "What is it, dear?"
    naomi troubled "(Who did I say it to?)"
    naomi relieved "Nothing. I just meant it."
    show kirako happy

    python:
        hideo_done = encounters["musician"] > 10
        hideo_close = hideo_done and get_stage("musician") >= 4
        yujiro_close = merchant_ending and get_stage("merchant") >= 4
        # Both stories finished, both under 6 points: the man with more points.
        # Hideo if it's a tie
        yujiro_ahead = (merchant_ending and not hideo_close
            and relationship_points["merchant"] > relationship_points["musician"])
        if yujiro_close and not hideo_close:
            story_flags["last_evening"] = "merchant"
        elif hideo_done and not yujiro_ahead:
            story_flags["last_evening"] = "musician"
        elif merchant_ending:
            story_flags["last_evening"] = "merchant"
        else:
            story_flags["last_evening"] = None

    # 6 points or more with both: she chooses
    if hideo_close and yujiro_close:
        show kirako happy
        kirako "And where will you be tonight, dear?"
        menu:
            naomi thinking "(It's my last day here. Who do I want to spend it with?)"
            "Hideo, at the cafe tonight":
                $ story_flags["last_evening"] = "musician"
                naomi blush "Here. With Hideo."
                show kirako wink
                kirako "I thought you might say that, dear."
            "Yujiro, at his office":
                $ story_flags["last_evening"] = "merchant"
                naomi blush "With Yujiro. At his office."
                show kirako wink
                kirako "Working on your last night? That man."

    # Hideo, if she isn't seeing him tonight. If the count is 10 and she never
    # got to the dance, he comes by himself later (musician_9b_last_day)
    if (encounters["musician"] >= 1 and story_flags["last_evening"] != "musician"
            and not (encounters["musician"] == 10 and not merchant_ending)):
        call last_day_goodbye_musician

    # Yujiro, if she isn't seeing him tonight
    if merchant_ending and story_flags["last_evening"] != "merchant":
        # His wheel, then merchant_goodbye
        if flag("merchant_delivery_told"):
            naomi thinking "(Yujiro asked me to be there when it arrives.)"
            show kirako wink
            kirako "Go on dear, you have somewhere to be, don't you?"
            naomi blush "..."
            naomi blush "I'll be back later."
        else:
            naomi thinking "(I should say goodbye to Yujiro, too.)"
            show kirako wink
            kirako "Go on dear, you have somewhere to be, don't you?"
            naomi blush "..."
            naomi blush "I'll be back later."
        $ visit_place("office")
        scene bg office:
            xalign 0.8 yalign 0.0
        with Fade(1.0,0.5,1.0)
        call merchant_12
    elif encounters["merchant"] >= 3 and not merchant_ending:
        call last_day_goodbye_merchant

    # Evening, at the same tables, so that Hideo can just walk in and she can
    # leave for Yujiro's from here. If she's seeing neither, kirako_last_evening
    # has its own start
    $ timeslot = 0
    if story_flags["last_evening"] or encounters["musician"] == 10:
        scene bg caferight_empty
        show cafetableright zorder 3.0
        if merchant_ending and story_flags["last_evening"] != "merchant":
            # Back from Yujiro's office
            show kirako happy
            with Fade(1.0,0.5,1.0)
            kirako "Did it turn, dear?"
            naomi happy "All the way round."
            show kirako wink
            kirako "And you're back before dark. Good girl."
            hide kirako with dissolve
        else:
            with Fade(1.0,0.5,1.0)
            naomi relieved "(That's the last cup washed.)"
        naomi troubled "(Maachan still isn't back.)"
    return

# Someone comes to say goodbye. Same room, so there's no fade
label last_day_visitor:
    if renpy.showing("kirako"):
        show kirako happy
        kirako "You've a visitor, dear."
        hide kirako with moveoutleft
    else:
        naomi thinking "(That's the door again.)"
    return

label last_day_goodbye_musician:
    # He stays the cellist, under 6 points: he left with the orchestra last night,
    # after giving her the ticket (musician_ending_cellist_leaves)
    if (encounters["musician"] > 10 and flag("musician_stays_cellist")
            and get_stage("musician") < 4 and flag("musician_cafe_show_seen")):
        if renpy.showing("kirako"):
            hide kirako with dissolve
        naomi troubled "(Hideo left with the orchestra last night.)"
        if flag("musician_gave_ticket"):
            window hide
            show ticket_front_new zorder 4:
                xalign 0.6 yalign 0.6 zpos 0 zoom 0.5
                easein 1.0 xalign 0.5 yalign 0.7 zpos 400 zoom 1.0
            pause
            naomi thinking "(There are notes on the back of his ticket, in pencil.)"
            naomi troubled "(It's our song. It stops halfway.)"
            hide ticket_front_new with dissolve
        return

    call last_day_visitor

    # His story isn't finished
    if encounters["musician"] <= 10:
        show musician shy with dissolve:
            xalign 0.5
        musician "Kirako said it's your last day."
        naomi happy "One last pudding?"
        window hide
        show expression "images/cafe/Pudding.webp" as goodbye_pudding zorder 3.0:
            xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
            easein 1.0 ypos 0.7 zpos 0
        pause
        show musician shy2
        musician "...It won't be the same."
        # What he said when they met (musician_0)
        naomi smirk "The pudding's the same either way."
        show musician shy
        musician "I didn't mean the pudding."
        naomi blush "..."
        hide musician
        hide goodbye_pudding
        with dissolve
        return

    if flag("musician_stays_cellist"):
        show musician shy with dissolve:
            xalign 0.5
        naomi relieved "I saved you a pudding."
        window hide
        show expression "images/cafe/Pudding.webp" as goodbye_pudding zorder 3.0:
            xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
            easein 1.0 ypos 0.7 zpos 0
        pause
        show musician happy
        naomi thinking "(He's tapping on the table. It's our song.)"
        show musician shy2
        musician "...I still don't know how it ends."
        naomi troubled "(Neither do I.)"
        hide musician
        hide goodbye_pudding
        with dissolve
        return

    show musician shy with dissolve:
        xalign 0.5
    # Under 6 points
    if get_stage("musician") < 4:
        musician "There's a tea house in Ueno. They've asked me to play there."
        naomi surprised "The shamisen?"
        show musician shy2
        musician "...Every week. It only has nine chairs."
        naomi relieved "That's plenty."
        # The chair he keeps is also in musician_ending
        show musician shy
        musician "I told them to sell eight."
        naomi surprised "Is one of them broken?"
        show musician shy2
        musician "...No."
        show musician happy
        musician "In case someone's late."
        naomi blush "..."
        hide musician with dissolve
        naomi thinking "(Nine chairs. One of them's mine.)"
        naomi troubled "(And my train's tonight.)"
        return

    # 6 points or more, but she's going to Yujiro. On the 30th he said he'd
    # saved something for her (musician_12_goodnight): it's the seat
    if flag("musician_cafe_show_seen"):
        naomi surprised "Hideo? You said this evening."
    else:
        naomi surprised "Hideo?"
    musician "Kirako said you were heading out tonight."
    naomi troubled "..."
    show musician happy
    musician "It's alright."
    show musician shy2
    musician "I saved you a seat. Do you have time for one song?"
    naomi relieved "I have time."
    # TODO: the shamisen recording
    window hide
    pause
    naomi thinking "(Why does this feel like after school?)"
    show musician happy
    musician "Go on. You'll be late."
    hide musician with dissolve
    return

# Yujiro's story isn't finished
label last_day_goodbye_merchant:
    call last_day_visitor
    show merchant frownside with dissolve:
        xalign 0.5
    merchant "A coffee."
    window hide
    show expression "images/cafe/Coffee.webp" as goodbye_coffee zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    naomi smirk "Business nearby?"
    show merchant thinkingside
    merchant "...I'll have to find another café."
    naomi relieved "There are plenty on this street."
    show merchant frown
    merchant "They all taste the same."
    naomi blush "..."
    hide merchant
    hide goodbye_coffee
    with dissolve
    return

## shorten weekend if no event, if dream provide end location as an option

label weekend_saturday:
    scene bg cafeleft with fade
    play music "<from 1 to 79.5>spring.mp3" loop if_changed
    naomi sleepy "It's Saturday."
    # Said once, on the first Saturday after she knows one of these places.
    # Not on the day of the show, or when she can visit one of them today.
    if ((unlock_imp_th or unlock_off_bldg) and not flag("weekend_closed_seen") and not musician_show_today()
            and not weekend_theatre_due() and not weekend_office_due()):
        $ set_flag("weekend_closed_seen")
        naomi thinking "(No rehearsals at the theatre today, and the offices are closed.)"
    if musician_show_today():
        naomi thinking "The cello performance is this afternoon."
    if merchant_event == True:
        naomi thinking "I have to go with Yujiro to the dance hall tonight."
        if "dress_flapper" in wardrobe_dress:
            naomi happy "I can wear that dress I bought."
        else:
            naomi troubled "I don't have anything appropriate to wear." 
    menu:
        naomi thinking "What should I do this morning?"
        "Visit the Imperial Theatre" if weekend_theatre_due():
            stop music fadeout 3.0
            call imperial_theatre
        "Visit Yujiro's office" if weekend_office_due():
            stop music fadeout 3.0
            call office_bldg
        "Try new recipe" if kitchen_open():
            call kitchen_start
        "Visit department store":
            stop music fadeout 3.0
            call dept_store
        "Visit Asakusa Shrine":
            stop music fadeout 3.0
            call shrine
        "Work a shift":
            call work_cafe_shift
    scene bg cafeleft with fade
    if musician_show_today():
        jump musician_show
    play music "<from 1 to 79.5>spring.mp3" loop if_changed
    menu:
        naomi thinking "What should I do this afternoon?"
        "Visit the Imperial Theatre" if weekend_theatre_due():
            stop music fadeout 3.0
            call imperial_theatre
        "Visit Yujiro's office" if weekend_office_due():
            stop music fadeout 3.0
            call office_bldg
        "Try new recipe" if kitchen_open():
            call kitchen_start
        "Visit department store":
            stop music fadeout 3.0
            call dept_store
        "Visit Asakusa Shrine":
            stop music fadeout 3.0
            call shrine
        "Work a shift":
            call work_cafe_shift
    if merchant_event == True:
        jump merchant_dance
    else:
        scene bg cafeleft with fade
        naomi sleepy "It's been a long day. I'll head to bed."
    jump evening_time

label weekend_sunday:
    scene bg cafeleft with fade
    if merchant_dream == True:
        $ merchant_dream = False
        show cat neutral
        naomi sleepy "I dreamt I was waking up. Someone was calling my name."
        naomi blush "...It smelled of cedarwood."
        show cat happy
        cat "Meow."
        hide cat with moveoutright
    # if merchant_dream == True:
    #     $ merchant_dream = False
    #     show cat eyeroll
    #     naomi sleepy "I had a strange dream."
    #     show cat neutral
    #     cat "What dream?"
    #     naomi troubled "I felt like I was waking from a long dream."
    #     naomi thinking "Someone was calling my name..."
    #     cat "Who?"
    #     naomi thinking "(...Cedarwood scent.)"
    #     naomi blush "Yujiro."
    #     show cat happy
    #     cat "Ask him about it."
    #     naomi surprised "And let him know I was dreaming about him?"
    #     naomi blush "That's too embarassing!"
    #     show cat neutral
    #     cat "You might discover something important."
    #     hide cat with moveoutright
    #     naomi troubled "Important?"
    #     naomi pain "Anyway..."
    naomi sleepy "It's Sunday."
    if doctor_event == True:
        naomi thinking "I have to meet Shiro for the movie later."
        if "dress_prim" in wardrobe_dress:
            naomi happy "I can wear that green dress I bought."
        else:
            naomi troubled "I don't have anything appropriate to wear."
    if musician_event == 3:
        naomi thinking "Oh yes, Hideo's taking me somewhere in the evening."
        naomi blush "It's a date...?"
        if "dress_modern" in wardrobe_dress:
            naomi blush "The kimono with the artistic pattern reminds me of Hideo... I could wear that."
        else:
            naomi troubled "I should wear a nicer kimono... In case it's a date."
            naomi thinking "The department store might have one with a bold, artistic print."
    elif musician_visit_today():
        # He hasn't asked her yet: he comes this evening (musician_11_visit)
        naomi thinking "(I wonder what Hideo's doing today.)"
        if "dress_modern" not in wardrobe_dress:
            naomi thinking "(Maybe I'll look at kimonos at the department store. Something bold and artistic.)"
            naomi blush "(...Not for any reason.)"
    menu:
        naomi thinking "Where should I go this morning?"
        "Visit the Imperial Theatre" if weekend_theatre_due():
            stop music fadeout 3.0
            call imperial_theatre
        "Visit Yujiro's office" if weekend_office_due():
            stop music fadeout 3.0
            call office_bldg
        "Try new recipe" if kitchen_open():
            call kitchen_start
        "Visit department store":
            call dept_store
        "Visit Asakusa Shrine":
            call shrine
        "Work a shift":
            call work_cafe_shift
    scene bg cafeleft with fade
    if doctor_event == True:
        jump doctor_movie
    else:
        play music "<from 1 to 79.5>spring.mp3" loop if_changed
        menu:
            naomi thinking "What should I do this afternoon?"
            "Visit the Imperial Theatre" if weekend_theatre_due():
                stop music fadeout 3.0
                call imperial_theatre
            "Visit Yujiro's office" if weekend_office_due():
                stop music fadeout 3.0
                call office_bldg
            "Try new recipe" if kitchen_open():
                call kitchen_start
            "Visit department store":
                call dept_store
            "Visit Asakusa Shrine":
                call shrine
            "Work a shift":
                call work_cafe_shift
    scene bg cafeleft with fade
    if musician_visit_today():
        call musician_11_visit
    if musician_event == 3:
        jump musician_tower
    naomi sleepy "It's been a long day. I'll head to bed."
    jump evening_time

label re_evening_time:
    scene bg bedroom with dissolve
    show kirako happy zorder 3.0 with moveinleft
    kirako "Here's your room."
    show bedroom_dresser zorder 2.0:
        zoom 0.5 xpos 1119 ypos 262 matrixcolor BrightnessMatrix(0.2)
    kirako "You can use the dresser to change or put on makeup."
    hide bedroom_dresser
    show calendar_wall zorder 2.0:
        xpos 1566 ypos 245 matrixcolor BrightnessMatrix(0.2)
    kirako "And a calendar. I've circled the last day of your stay."
    naomi thinking "(A whole month...)"
    hide calendar_wall
    show bedroom_bed zorder 2.0:
        zoom 0.5 xalign 0.0 yalign 1.0 matrixcolor BrightnessMatrix(0.2)
    kirako "Just hop into bed when you're ready to end the day!"
    hide bedroom_bed
    naomi relieved "Got it, thank you!"
    kirako "Have a good rest."
    hide kirako with moveoutleft
    show cat eyeroll:
        xpos -0.5 ypos 0.2 zoom 2.5 blur 10.0
        easein 3.0 xalign 0.7 yalign 0.0 zoom 1.0 blur 0.0
    cat "Meow."
    naomi happy "Aww hello! It's you again."
    show cat huff:
        xalign 0.7 yalign 0.0 zoom 1.0 blur 0.0
    cat "Meow."
    naomi troubled "You know, I just can't recall anything."
    show cat neutral:
        xalign 0.7
    naomi relieved "But since I'm here, I'll do what I can to help Kirako."
    cat "Meow."
    naomi thinking "Hopefully along the way, I'll remember something."
    naomi sleepy "But now, it's time for bed."
    cat "Meow."
    hide cat with moveoutbottom
    naomi relieved "Goodnight to you too."
    call screen bedroom

## Ends a half-day activity and moves on to the next part of the day.
##
##   call end_activity()                    -> afternoon: Asakusa map
##   call end_activity("ginza_small")       -> afternoon: Ginza map
##   call end_activity("kitchen_afternoon", "kitchen_evening")
##                                          -> custom afternoon/evening scenes
##
## On weekends it returns to the weekend menu that called the activity.
## Always use `call` (not `jump`) so the arguments are passed; the label
## discards its own return address so the call stack doesn't grow.
##
## Note: pop_call() also discards the label's parameters, so the jump
## target is copied into activity_next before popping.
default activity_next = None

label end_activity(afternoon="asakusa_small", evening="evening_time"):
    $ timeslot -= 1
    if dayofweeknumber > 5:
        $ renpy.pop_call()
        return
    $ activity_next = afternoon if timeslot >= 1 else evening
    $ renpy.pop_call()
    jump expression activity_next

label evening_time:

    # Checked first, because the evening's events change it
    $ kirako_evening_free = not kirako_story_busy()
    $ maachan_tonight = False
    if merchant_event == True and dayofweeknumber == 6:
        call merchant_dance
    else:    
        if musician_cafe_night_today():
            call musician_cafe_night
        if musician_concert_today():
            call musician_12
        if musician_visit_today():
            scene bg cafeleft with fade
            call musician_11_visit
            jump musician_tower
        # Kirako and Maachan's story (script_05_kirako.rpy)
        if kirako_evening_free and kirako_story_due("evening"):
            call expression kirako_story_label()
        $ maachan_tonight = kirako_evening_free and kirako_story_due("night")
        scene bg bedroom with dissolve
        call screen bedroom

label end_day:
    menu:
        "End the day":
            naomi sleepy "It's been a long day. I'll head to bed now."
            window hide
            call screen calendar_night with dissolve
            if merchant_dream == True and get_stage("merchant") >= 2:
                $ day_display = False
                define fadehold = Fade (1.0,1.0,2.0)
                image black1 = "black_1.webp"
                image black2 = "black_2.webp"
                show black1:
                    xalign 0.5 yalign 1.0
                show black2:
                    xalign 0.5 yalign 0.0
                show text "{color=#ffffff}'Naomi... Naomi...'{/color}":
                    xalign 0.5 yalign 0.8
                with fadehold
                pause
                scene bg irl:
                    xalign 0.5 yalign 0.0 blur 20.0 matrixcolor BrightnessMatrix(0.5)
                    easein 4.8 blur 10.0 matrixcolor BrightnessMatrix(0.2)
                    pause 0.5
                    xalign 1.0 zoom 0.8 blur 15.0 matrixcolor BrightnessMatrix(0.4)
                show black1:
                    xalign 0.5 yalign 1.0 #full close
                    easein 3.5 yalign 1.3 #part open
                    pause 0.5
                    easein 2.5 yalign 1.0 #full close
                show black2:
                    xalign 0.5 yalign 0.0 #full close
                    easein 3.5 yalign -0.3 #part open
                    pause 0.5
                    easein 2.5 yalign 0.0 #full close
                show text "{color=#ffffff}Cedarwood scent...{/color}":
                    xalign 0.5 yalign 0.8
                pause
                $ day_display = True
                jump next_morning
            if doctor_dream == True and doctor_courage > 2:
                $ day_display = False
                define fadehold = Fade (1.0,1.0,2.0)
                image black1 = "black_1.webp"
                image black2 = "black_2.webp"
                show black1:
                    xalign 0.5 yalign 1.0
                show black2:
                    xalign 0.5 yalign 0.0
                show text "{color=#ffffff}'Naomi, I'm here...'{/color}":
                    xalign 0.5 yalign 0.8
                with fadehold
                pause
                scene bg irl:
                    xalign 0.5 yalign 0.0 blur 20.0 matrixcolor BrightnessMatrix(0.5)
                    easein 4.8 blur 10.0 matrixcolor BrightnessMatrix(0.2)
                    pause 0.5
                    xalign 1.0 zoom 0.8 blur 15.0 matrixcolor BrightnessMatrix(0.4)
                show black1:
                    xalign 0.5 yalign 1.0 #full close
                    easein 3.5 yalign 1.3 #part open
                    pause 0.5
                    easein 2.5 yalign 1.0 #full close
                show black2:
                    xalign 0.5 yalign 0.0 #full close
                    easein 3.5 yalign -0.3 #part open
                    pause 0.5
                    easein 2.5 yalign 0.0 #full close
                show text "{color=#ffffff}So warm...{/color}":
                    xalign 0.5 yalign 0.8
                pause
                show text "{color=#ffffff}The feeling of someone's hand in mine...{/color}":
                    xalign 0.5 yalign 0.8
                pause
                $ day_display = True
                jump next_morning
            if musician_dream == True:
                $ day_display = False
                define fadehold = Fade (1.0,1.0,2.0)
                image black1 = "black_1.webp"
                image black2 = "black_2.webp"
                show black1:
                    xalign 0.5 yalign 1.0
                show black2:
                    xalign 0.5 yalign 0.0
                show text "{color=#ffffff}Someone's playing... close by.{/color}":
                    xalign 0.5 yalign 0.8
                with fadehold
                pause
                scene bg irl:
                    xalign 0.5 yalign 0.0 blur 20.0 matrixcolor BrightnessMatrix(0.5)
                    easein 4.8 blur 10.0 matrixcolor BrightnessMatrix(0.2)
                    pause 0.5
                    xalign 1.0 zoom 0.8 blur 15.0 matrixcolor BrightnessMatrix(0.4)
                show black1:
                    xalign 0.5 yalign 1.0 #full close
                    easein 3.5 yalign 1.3 #part open
                    pause 0.5
                    easein 2.5 yalign 1.0 #full close
                show black2:
                    xalign 0.5 yalign 0.0 #full close
                    easein 3.5 yalign -0.3 #part open
                    pause 0.5
                    easein 2.5 yalign 0.0 #full close
                show text "{color=#ffffff}Don't stop...{/color}":
                    xalign 0.5 yalign 0.8
                pause
                $ day_display = True
                jump next_morning
            else:
                jump next_morning
        "Stay up":
            call screen bedroom

label movie_theatre:
    
    scene bg movie theatre
    pause
    jump asakusa_small

label dojo:
    
    scene bg dojo
    $ strength += 1
    if strength >= 3:
        "I encounter a monster"
    elif strength >= 2:
        "I became stronger"
    elif strength >= 1:
        "I died"
    call end_activity()

label tokyo_station:

    scene bg station
    pause
    call end_activity("ginza_small")

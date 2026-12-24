
label cafe_game:
    $ setup_cafe_round()
    call screen cafe_game
    return
    
# Entering the cafe from the map: offer the kitchen if it's open.
label work_cafe:
    scene bg cafeleft
    play music "<from 1 to 79.5>spring.mp3" loop if_changed
    if kitchen_open():
        menu:
            naomi thinking "What should I do at the cafe?"
            "Try new recipe":
                jump kitchen_start
            "Work a shift":
                pass
    # falls through to work_cafe_shift

# Start a shift directly. Use this from menus that already offer
# "Try new recipe", so the player isn't asked twice.
label work_cafe_shift:
    scene bg cafeleft
    play music "<from 1 to 79.5>spring.mp3" loop if_changed
    naomi happy "I'll work a shift at the cafe!"
    
    # $ renpy.random.shuffle(cafe_menu)
    $ cafe_menu = []
    call screen cafe_menu with pushleft

# ============================================
# CAFE VISIT CHECK
# ============================================
label check_cafe_visits:

    python:
        eligible = []
        already_picked = set()
        fixed_chars_today = []
        forced_char = None
        visit_reason = {}

        # Check for forced encounter triggers first
        for char, triggers in cafe_encounter_triggers.items():
            if char not in unlocked_chars or visited_today[char]:
                continue
            trigger = triggers.get(encounters[char])
            if trigger:
                item_match = trigger["item"] in cafe_menu
                cond_match = trigger["condition"]() if trigger["condition"] else True
                if item_match and cond_match:
                    forced_char = char
                    visit_reason[char] = trigger["item"]
                    break


        if forced_char:
            already_picked.add(forced_char)
            fixed_chars_today.append(forced_char)

        # Pass 1: fixed items (excluding forced)
        for item in cafe_menu:
            mapping = item_to_character.get(item)
            if mapping is None or isinstance(mapping, list):
                continue
            if casual_paused(mapping):
                continue
            if mapping in unlocked_chars and not visited_today[mapping] and mapping not in already_picked:
                eligible.append(mapping)
                visit_reason[mapping] = item
                already_picked.add(mapping)
                fixed_chars_today.append(mapping)

        # Pass 2: randomized items (excluding forced)
        for item in cafe_menu:
            mapping = item_to_character.get(item)
            if mapping is None or not isinstance(mapping, list):
                continue
            candidates = [
                c for c in mapping
                if c in unlocked_chars and not visited_today[c] and c not in already_picked
                and not casual_paused(c)
            ]
            if candidates:
                if renpy.random.random() < CATCHUP_CHANCE:
                    candidates_sorted = sorted(candidates, key=lambda c: total_visits[c])
                else:
                    candidates_sorted = sorted(candidates, key=lambda c: encounters[c], reverse=True)
                chosen = candidates_sorted[0]
                eligible.append(chosen)
                visit_reason[chosen] = item
                already_picked.add(chosen)

        # Slot selection
        visiting_chars = []
        if forced_char:
            visiting_chars.append(forced_char)
            if eligible:
                renpy.random.shuffle(eligible)
                visiting_chars.append(eligible[0])
        elif eligible:
            renpy.random.shuffle(eligible)
            pool = fixed_chars_today if fixed_chars_today else eligible
            if renpy.random.random() < CATCHUP_CHANCE:
                visiting_chars.append(sorted(pool, key=lambda c: total_visits[c])[0])
            else:
                visiting_chars.append(sorted(pool, key=lambda c: encounters[c], reverse=True)[0])
            remaining = [c for c in eligible if c not in visiting_chars]
            if remaining:
                visiting_chars.append(renpy.random.choice(remaining))

    # ---- Slot 1 ----
    if len(visiting_chars) >= 1:
        $ char1 = visiting_chars[0]
        $ visited_today[char1] = True
        $ total_visits[char1] += 1

        python:
            override1 = None
            num1 = encounters[char1]
            trigger = cafe_encounter_triggers.get(char1, {}).get(num1)
            if trigger:
                item_match = trigger["item"] in cafe_menu
                cond_match = trigger["condition"]() if trigger["condition"] else True
                if item_match and cond_match:
                    override1 = char1 + "_" + str(num1)

        if override1:
            $ encounters[char1] += 1
            call expression override1
        else:
            call expression "casual_" + char1

    # ---- Slot 2 (skipped if slot 1 was a story encounter) ----
    if len(visiting_chars) >= 2 and not override1:
        $ char2 = visiting_chars[1]
        $ visited_today[char2] = True
        $ total_visits[char2] += 1

        python:
            override2 = None
            num2 = encounters[char2]
            trigger = cafe_encounter_triggers.get(char2, {}).get(num2)
            if trigger:
                item_match = trigger["item"] in cafe_menu
                cond_match = trigger["condition"]() if trigger["condition"] else True
                if item_match and cond_match:
                    override2 = char2 + "_" + str(num2)

        if override2:
            $ encounters[char2] += 1
            call expression override2
        else:
            call expression "casual_" + char2

    return

label after_work_cafe:
    scene bg caferight
    # Recreate ending scene
    image order0 = "images/cafe/[cafe_menu[0]].png"
    show order0:
        xalign 0.22 yalign 0.55 xzoom 0.1 yzoom 0.1
    image order1 = "images/cafe/[cafe_menu[1]].png"
    show order1:
        xalign 0.5 yalign 0.55 xzoom 0.1 yzoom 0.1
    image order2 = "images/cafe/[cafe_menu[2]].png"
    show order2:
        xalign 0.8 yalign 0.55 xzoom 0.1 yzoom 0.1

    # Kirako's talk about the move closes this shift, so keep Yujiro
    # away today; merchant_4 then plays on a later shift.
    $ kirako_talk_due = flag("merchant_new_dish") and not flag("kirako_move_seen")
    if kirako_talk_due:
        $ visited_today["merchant"] = True
    $ kirako_theatre_due = encounters["musician"] >= 4 and not flag("kirako_theatre_seen")

    call check_cafe_visits

    if flag("merchant_setback_seen") and not flag("merchant_tally_seen") and "Steak" in cafe_menu:
        call merchant_cafe_tally

    if kirako_talk_due:
        # Opens with Kirako's interrupted "Thank you for your-"
        call kirako_move_talk
    elif kirako_theatre_due:
        call kirako_theatre_talk
    else:
        show cafetableright zorder 3.0
        show kirako happy with dissolve
        kirako "Thank you for your help Naomi!"
    # $ tips = renpy.random.randint(10, 15)
    $ money += shift_tips
    kirako "Here you go, [shift_tips] yen in tips today."

    call end_activity("cafe_afternoon", "cafe_evening")

# Shared end-of-shift scenes (also used by musician encounters at the cafe)
label cafe_afternoon:
    naomi happy "Thank you!"
    hide kirako with moveoutleft
    scene bg cafeleft with pushright
    menu:
        naomi thinking "What should I do this afternoon?"
        "Try new recipe" if kitchen_open():
            jump kitchen_start
        "Work a shift":
            jump work_cafe_shift
        "Go out":
            stop music fadeout 3
            jump asakusa_small

label cafe_evening:
    kirako "Have a good rest, dear."
    naomi happy "You too, good night!"
    stop music fadeout 3
    jump evening_time


# ============================================
# CASUAL VISITS
# ============================================

label casual_musician:    
    show cafetableright zorder 3.0
    if encounters["musician"] == 2:
        call musician_2
    else:
        if 4 <= encounters["musician"] <= 6:
            show fans_less with dissolve
        show musician shy with dissolve:
            xalign 0.5
        naomi happy "Craving something sweet today?"
        show musician shy2
        musician "Yeah, pudding please."
        naomi happy "Coming right up!"
        window hide
        show pudding zorder 3.0:
            xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
            easein 1.0 ypos 0.7 zpos 0
        pause
        naomi relieved "Here you go!"
        show musician happy
        musician "Thanks."
    if 4 <= encounters["musician"] <= 6:
        customer "Pudding, please!"
        naomi happy "Right up!"
        show musician shy
        musician "There's been more customers lately."
        naomi smirk "Yeah, the pudding's been selling out lately."
        show musician thinking
        musician "Selling out?"
        naomi smirk "Don't worry, we keep one just for you."
        show musician happy
        musician "Thanks."
    if encounters["musician"] == 9:
        naomi troubled "How was rehearsal today?"
        show musician shy
        musician "...Fine."
        naomi troubled "..."
        show musician shy2
        musician "It really was. I've been..."
        show musician shy
        musician "Back to my usual."
        naomi relieved "Alright."
        show musician happy
        musician "...Thanks for asking."
    if encounters["musician"] == 10:
        show musician shy2
        musician "...I'll be at the theatre then."
        naomi happy "See you there!"
    if encounters["musician"] == 11:
        naomi happy "How's the song coming along?"
        show musician thinking
        musician "...It's coming along."
        naomi happy "Coming along, huh."
        show musician happy
        musician "I'll keep working at it."
    if encounters["musician"] == 12:
        naomi happy "How's the song coming along?"
        show musician thinking
        musician "...Could use some inspiration."
        show musician troubled
        musician "Don't forget about this Sunday."
        naomi blush "I won't."
        show musician happy
        musician "Good."
    hide musician
    hide pudding
    hide fans_less
    with dissolve
    return

label casual_doctor:
    "Dr. Yumoto drops in on his way from the hospital."
    return

label casual_merchant:
    show cafetableright zorder 3.0
    if encounters["merchant"] == 2:
        call merchant_2
    elif encounters["merchant"] == 4:
        call merchant_cafe_waiting
    elif 5 <= encounters["merchant"] <= 7:
        call merchant_cafe_busy
    else:
        $ order = visit_reason.get("merchant", "Coffee")
        show merchant frownside with dissolve:
            xalign 0.5
        if order == "Steak":
            merchant "The steak."
        elif order == "Curry":
            merchant "Curry rice."
        else:
            merchant "A coffee."
        naomi happy "Coming right up."
        window hide
        show expression ("images/cafe/" + order + ".png") as order_dish zorder 3.0:
            xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
            easein 1.0 ypos 0.7 zpos 0
        pause
        if get_stage("merchant") <= 1:
            naomi thinking "In the area again?"
            show merchant frown
            merchant "I had business nearby."
            show merchant frownside
            hide merchant with dissolve
        elif get_stage("merchant") <= 3:
            naomi smirk "Business nearby again?"
            show merchant frownside
            merchant "...Yes."
            hide merchant with dissolve
        else:
            naomi smirk "Let me guess. Business nearby?"
            show merchant frown
            merchant "..."
            show merchant happy
            merchant "Something like that."
            naomi blush "..."
            show merchant frownside
            hide merchant with dissolve
        hide order_dish with dissolve
    return


# ============================================
# KIRAKO SCENES
# ============================================

# Kirako sees the café full of theatre fans (after musician_3)
label kirako_theatre_talk:
    show cafetableright zorder 3.0
    show kirako happy with dissolve
    kirako "Every table, Naomi!"
    show kirako pout
    kirako "I'd forgotten what that looks like."
    naomi happy "They're from the Imperial Theatre."
    naomi thinking "The cellist there comes here for pudding. Hideo."
    show kirako happy
    kirako "That shy boy? All this fuss is for him?"
    naomi smirk "He's famous, you know."
    show kirako pout
    kirako "He never said."
    naomi thinking "..."
    naomi troubled "If they keep coming, would it be enough?"
    kirako "..."
    show kirako happy
    kirako "If it's like this every night? We might just make it."
    naomi happy "Then I'll keep going back to the theatre."
    show kirako wink
    kirako "For the customers?"
    naomi blush "For the customers!"
    show kirako happy
    kirako "Of course, dear."
    naomi relieved "(It's working.)"
    $ set_flag("kirako_theatre_seen")
    return

# Naomi tells Kirako about the move (after merchant_3)
label kirako_move_talk:
    show cafetableright zorder 3.0
    show kirako happy with dissolve
    kirako "Thank you for your-"
    naomi thinking "(I should tell her about the move.)"
    show kirako pout
    kirako "What's the matter, my dear?"
    naomi troubled "Kirako... You said customers have been scarce lately."
    show kirako angry
    kirako "Yes, well. It's been affecting everyone on this street, frankly."
    naomi thinking "What if I told you, there might be a way to change that?"
    show kirako pout
    kirako "..."
    naomi thinking "There's someone who's been coming in for coffee."
    naomi thinking "He's a director in Fujiya."
    show kirako happy
    kirako "Fujiya? The big department store in Ginza?"
    naomi happy "They're opening a new store here in Asakusa."
    naomi happy "And he wants Cafe Diamond inside it."
    show kirako pout
    kirako "Inside a department store? My café?"
    naomi thinking "We would have business from people visiting the department store."
    naomi happy "And our regulars will still be able to come visit."
    show kirako pout
    kirako "..."
    naomi troubled "But nothing's decided yet, we just started talking about it."
    naomi troubled "I wanted to talk to you about it first before-"
    show kirako happy
    kirako "I think it's worth a try!"
    naomi surprised "You don't mind?"
    show kirako wink
    kirako "On one condition."
    show kirako pout
    kirako "It stays Cafe Diamond. Not 'Fujiya Café' or some such."
    naomi happy "I'll make sure of it."
    show kirako wink
    kirako "A whole café, just for you. How romantic."
    naomi blush "It's business!"
    show kirako happy
    kirako "Sure, dear."
    $ set_flag("kirako_move_seen")
    return

label doctor_0:
    show cafetableright zorder 3.0
    show cat neutral zorder 4.0 with moveinright:
        xpos 1.0
    $ doctor_name = "???"
    show doctor indifferent with moveinleft:
        xalign 0.5 xzoom -1.0
    image doctor glitched:
        glitch("doctor happyside")
        pause 0.1
        glitch("doctor happyside",offset=60,randomkey=None)
        pause 0.1
        glitch("doctor happyside")
        pause 0.1
        "doctor happyside"
    show doctor glitched:
        xzoom -1.0
    doctor "Maachan."
    show cat scared:
        xpos 1.0
    play sound "<from 1 to 2>cat_yowl.mp3"
    cat "Mew!"
    show cat scared:
        xpos 1.0
        easein 0.5 xpos 2.5 ypos 0.5 zoom 2.5 blur 10.0
    show doctor bummed
    doctor "..."
    hide cat
    show bg caferight as bg_copy at atl_dizzy
    if persistent.haptics_enabled:
        $ renpy.vibrate(0.5)
    naomi pain "Unngh!" with vpunch
    show doctor concerned
    doctor "Are you alright?"
    naomi pain "...I felt dizzy suddenly."
    naomi relieved "But I'm fine now."
    show doctor concerned:
        zoom 1.0
        ease 1.5 yalign 0.3 zoom 2.0
    doctor "You look a little pale."
    naomi blush "I feel fine!"
    show doctor concerned:
        zoom 2.0 yalign 0.3
        ease 1.5 yalign 0 zoom 1.0
    doctor "You look flushed. Are you feverish?"
    naomi blush "..."
    show doctor thinking:
        zoom 1.0 xzoom 1.0
    doctor "Please come by the hospital for a check-up."
    naomi surprised "Hospital?"
    show doctor concerned
    doctor "Yes. Near Ginza."
    show doctor indifferent
    doctor "Just tell the nurse you're here to see Dr Yumoto."
    naomi blush "...Dr Yumoto."
    $ doctor_name = "Dr Yumoto"
    naomi happy "Are you a regular customer?"
    naomi thinking "You knew Maachan..."
    show doctor happyside
    doctor "Yes, I come here often."
    show doctor bummed
    doctor "But I've yet to befriend Maachan..."
    show doctor concerned
    doctor "Are you new here?"
    naomi happy "Yes."
    naomi blush "Please be patient with me."
    show doctor happy
    doctor "Likewise."
    naomi surprised "Oh!"
    naomi troubled "I completely forgot to take your order."
    show doctor blush
    doctor "I forgot, too."
    show doctor happyside
    doctor "I'll have a cake, please."
    naomi blush "Right away."
    window hide
    image cake = "images/cafe/Cake.png"
    show cake zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    doctor "Thank you."
    show doctor happy
    doctor "Remember to come by the hospital after your shift."
    show doctor happyside
    naomi happy "Thank you!"
    $ unlock_hosp = True
    $ encounters["doctor"] += 1
    hide doctor
    hide cake
    with moveoutleft
    naomi blush "I do feel a little warm, now."
    naomi troubled "That dizzy spell came out of nowhere, too."
    naomi thinking "I should pay him a visit."
    return

label soldier_2:
    show cafetableright zorder 3.0
    show soldier happy with moveinleft
    pause
    hide soldier
    with moveoutleft
    return

label fighter_2:
    show cafetableright zorder 3.0
    $ fighter_name = "???"
    $ guy_display = True
    show fighter angry with moveinleft:
        xalign 0.5
    fighter "That bastard! I shall beat him once I've had my katsudon!"
    naomi surprised "!!!"
    naomi happy "You're the guy from the shrine!"
    show fighter surprised
    fighter "!!!"
    show fighter grin
    fighter "I knew we'd meet again."
    show fighter determined
    naomi blush "..."
    # naomi blush "Anyway..."
    # naomi thinking "...Beat him?"
    # show fighter angry
    # fighter "Some arrogant bastard challenged my dojo while I was out."
    # show fighter determined
    # fighter "I'm going to his dojo to show him his place!"
    # naomi troubled "I see..."
    # menu:
    #     "Treat him (5 yen)" if money >= 5:
    #         $ money -= 5
    #         naomi happy "Katsudon on the house, just for you."
    #         naomi happy "For luck!"
    #         show fighter surprised
    #         fighter "Really?"
    #         show fighter blush
    #         if "omikuji_daikichi_half" in inventory:
    #             $ fighter_affection += 2
    #         elif "omikuji_daikichi" in inventory:
    #             $ fighter_affection += 1
    #         pause
    #         show fighter determined
    #         fighter "Great! I'm gonna beat that guy this time for sure!"
    #     "Banter back":
    #         naomi happy "Indeed the good fortune came true."
    #         naomi happy "So, one katsudon for you?"
    #         show fighter grin
    #         fighter "Yes!"
    #         show fighter determined
    #         fighter "I shall defeat that guy today!"
    naomi happy "Here is your katsudon!"
    window hide
    image katsudon = "images/cafe/Katsudon.png"
    show katsudon zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    $ unlock_dojo = True
    $ guy_display = False
    hide fighter
    with moveoutleft
    return


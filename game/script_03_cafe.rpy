
label cafe_game:
    $ setup_cafe_round()
    $ start_order_group()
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
    $ update_cafe_customers()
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
                and encounters[c] > 0   # only people Naomi has already met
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
        # Kirako is still there after merchant_2
        if renpy.showing("kirako"):
            hide kirako with dissolve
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
    show cafe_plates

    $ kirako_theatre_due = encounters["musician"] >= 4 and not flag("kirako_theatre_seen")
    if kirako_theatre_due:
        $ visited_today["musician"] = True

    call check_cafe_visits

    # Pudding brings Hideo's fans even when he isn't here
    if fans_at_cafe() and not kirako_theatre_due and "musician" not in visiting_chars:
        call cafe_fans_visit

    # Yujiro's route, after the offer: the tally (keep path) and hearing about Endo
    if encounters["merchant"] == 10 and not flag("merchant_tally_seen") and "Steak" in cafe_menu and merchant_after_offer_day():
        call merchant_cafe_tally
    if encounters["merchant"] >= 10 and not flag("merchant_endo_heard") and merchant_after_offer_day():
        call merchant_cafe_endo

    if kirako_theatre_due:
        # Only reached if Naomi stayed to listen in musician_3
        show cafetableright zorder 3.0
        hide kirako
        show fans_less
        with dissolve
        fan "This is it! Cafe Diamond!"
        fan "We came all the way from the Imperial Theatre!"
        naomi surprised "(Those are Hideo's fans! The ones I gave directions to!)"
        naomi happy "You found us!"
        fan "I brought all my friends, too."
        naomi relieved "(They really came.)"
        hide fans_less with dissolve
        call kirako_theatre_talk
    else:
        show cafetableright zorder 3.0
        show kirako happy with dissolve
        kirako "Thank you for your help Naomi!"
        # Between the show and the cafe night: Hideo hasn't come for his pudding
        if (flag("musician_show_seen") and not flag("musician_cafe_night_seen")
                and "Pudding" in cafe_menu and not flag("kirako_no_hideo_seen")):
            $ set_flag("kirako_no_hideo_seen")
            show kirako pout
            kirako "No Hideo today?"
            naomi relieved "He must be busy getting ready."
            kirako "..."
            show kirako happy
            kirako "I'm sure that's it, dear."
        # After the missed cafe night, until Hideo comes back
        if (flag("musician_cafe_night_seen") and encounters["musician"] == 9
                and not flag("kirako_quiet_seen")):
            $ set_flag("kirako_quiet_seen")
            show kirako pout
            kirako "Quiet today."
            naomi troubled "..."
            show kirako happy
            kirako "Well. More cake for us."
    # Kirako notices when it's busier than the last shift
    # (her theatre talk already has plenty to say, so it waits for the next one)
    if not kirako_theatre_due:
        if cafe_customers > kirako_noticed:
            call expression "kirako_busier_" + str(cafe_customers)
        $ kirako_noticed = cafe_customers

    # Hideo's fans leave extra tips
    $ fan_tips = 0
    if kirako_theatre_due:
        $ fan_tips = TIP_FANS_FIRST
    elif fans_at_cafe() and not kirako_theatre_due:
        $ fan_tips = renpy.random.randint(TIP_FANS_MIN, TIP_FANS_MAX)
    $ shift_tips += fan_tips

    $ money += shift_tips
    $ change_cafe_health(CAFE_SHIFT)
    if fan_tips >= TIP_FANS_FIRST:
        kirako "Here you go, [shift_tips] yen in tips today."
        naomi surprised "(That's more than I usually get!)"
    elif fan_tips > 0:
        kirako "Here you go, [shift_tips] yen in tips today. The theatre crowd left extra!"
    else:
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
    if musician_cafe_night_today() or musician_concert_today():
        kirako "Go and freshen up, dear. It's nearly time!"
    else:
        kirako "Have a good rest, dear."
        naomi happy "You too, good night!"
    stop music fadeout 3
    jump evening_time


# Kirako's comment when the cafe goes up to 5 or 7 customers
label kirako_busier_5:
    show kirako pout
    kirako "Is it just me, or was the cafe busier today?"
    naomi happy "It's not just you!"
    show kirako happy
    kirako "Lovely! I'd better bake more cake."
    return

label kirako_busier_7:
    show kirako happy
    kirako "Not one empty chair, Naomi!"
    show kirako pout
    kirako "I had to eat my cake standing up."
    naomi smirk "What a terrible problem to have."
    show kirako wink
    kirako "Isn't it just?"
    show kirako happy
    return


# Hideo's fans come for the pudding on a day he isn't here
label cafe_fans_visit:
    show cafetableright zorder 3.0
    hide kirako
    show fans_less
    with dissolve
    $ fan_line = renpy.random.choice([
        "Is Hideo-sama here today?",
        "Is this where Hideo-sama sits?",
        "The same pudding as Hideo-sama, please!",
    ])
    fan "[fan_line]"
    naomi happy "Pudding, coming right up!"
    hide fans_less with dissolve
    return


# ============================================
# CASUAL VISITS
# ============================================

label casual_musician:    
    show cafetableright zorder 3.0
    # Tea but no Pudding today: his story scenes wait for the pudding
    if visit_reason.get("musician", "Pudding") == "Tea":
        call casual_musician_tea
        return
    if encounters["musician"] == 2:
        # Return here: musician_2 raises the count to 3
        call musician_2
        return
    else:
        # First visit after the tower, if he's left the orchestra
        $ musician_two_spoons = (musician_ending and not flag("musician_stays_cellist")
            and relationship_points["musician"] >= 6 and not flag("musician_after_tower_seen"))
        if fans_at_cafe():
            show fans_less with dissolve
        show musician shy with dissolve:
            xalign 0.5
        if encounters["musician"] >= 3:
            naomi happy "The usual?"
            show musician shy2
            if musician_two_spoons:
                musician "...Two spoons, please."
                naomi blush "..."
            else:
                musician "Yes, please."
        else:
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
    if encounters["musician"] == 1:
        if flag("casual_musician_1_seen"):
            naomi troubled "I still haven't made it to the theatre."
            show musician shy
            musician "It's not going anywhere."
        else:
            $ set_flag("casual_musician_1_seen")
            naomi thinking "I haven't been to the Imperial Theatre yet."
            show musician shy
            musician "It's hard to miss. Just follow the crowd."
            naomi surprised "Are they all there for the show?"
            show musician shy2
            musician "...Something like that."
    if encounters["musician"] == 3:
        if flag("casual_musician_3_seen"):
            show musician thinking
            musician "No pudding at the theatre yet?"
            naomi blush "Soon! I promise."
            show musician happy
            musician "I'll wait."
        else:
            $ set_flag("casual_musician_3_seen")
            naomi happy "I'm bringing pudding to the theatre soon!"
            show musician thinking
            musician "Come during the break."
            naomi thinking "Is that when people are hungriest?"
            show musician happy
            musician "It's when I am."
    if 4 <= encounters["musician"] <= 6:
        fan "Pudding, please!"
        naomi happy "Right up!"
        if flag("casual_musician_5_seen"):
            naomi thinking "(He's at the corner table again.)"
            naomi thinking "(It'd be quieter for him without the pudding.)"
        else:
            $ set_flag("casual_musician_5_seen")
            show musician shy
            musician "There's been more customers lately."
            naomi happy "It's the theatre crowd. That was your idea!"
            show musician happy
            musician "...I'm glad."
            naomi thinking "(He's moved to the corner table today.)"
    if 7 <= encounters["musician"] <= 8:
        naomi thinking "(He's tapping on the table. It's our song.)"
        naomi relieved "(I don't think he knows he's doing it.)"
    if encounters["musician"] == 9:
        # After musician_8, before the show
        if flag("casual_musician_9_seen_twice"):
            hide musician
            hide fans_less
            with dissolve
            naomi thinking "(He's fallen asleep at the corner table.)"
            naomi relieved "(I'll wake him for the last tram.)"
        elif flag("casual_musician_9_seen"):
            $ set_flag("casual_musician_9_seen_twice")
            naomi smirk "That's your second pudding today."
            show musician shy2
            musician "...It's a long week."
        else:
            $ set_flag("casual_musician_9_seen")
            naomi thinking "Ready for Saturday?"
            show musician shy
            musician "...Getting there."
            naomi smirk "Eat up, then."
            show musician happy
            musician "Is that your cure for everything?"
            naomi happy "It's worked so far."
    if encounters["musician"] == 10:
        show musician shy2
        musician "...I'll be at the theatre then."
        naomi happy "See you there!"
    if encounters["musician"] >= 11 and flag("musician_stays_cellist"):
        fan "Hideo-sama! Over here!"
        show musician happy
        musician "..."
        naomi thinking "(He smiles at every one of them.)"
        if encounters["musician"] == 12 and musician_event == 3:
            show musician shy
            musician "Don't forget about this Sunday."
            naomi blush "I won't."
        elif musician_ending and not flag("musician_after_tower_seen"):
            # First visit after the tower
            $ set_flag("musician_after_tower_seen")
            naomi smirk "Quieter at the tower?"
            show musician shy2
            musician "...Yeah."
            show musician shy
            musician "I liked it there."
    elif encounters["musician"] == 11:
        naomi happy "How's the song coming along?"
        show musician thinking
        musician "...It's coming along."
        naomi happy "Coming along, huh."
        show musician happy
        musician "I'll keep working at it."
    # Only until the date: nothing to remind her of afterwards
    elif encounters["musician"] == 12 and musician_event == 3:
        naomi happy "How's the song?"
        show musician shy2
        musician "...Still no ending."
        show musician shy
        musician "Sunday, though."
        naomi blush "Sunday."
    # After the tower, until the concert on the 30th. No points
    elif musician_ending:
        call casual_musician_after_tower
    hide musician
    hide pudding
    hide fans_less
    with dissolve
    return

# After the tower, if he's left the orchestra: two scenes, then he taps the song.
# With 6 points or more, the first one starts with "Two spoons" (casual_musician)
label casual_musician_after_tower:
    if not flag("musician_after_tower_seen"):
        $ set_flag("musician_after_tower_seen")
        if relationship_points["musician"] >= 6:
            # The dizzy spell at the tower, where she said it was cold
            show musician shy
            musician "You were so pale. At the tower."
            naomi relieved "I'm fine now."
            show musician shy2
            musician "...I waited outside. Until your light went out."
            naomi surprised "In that cold?"
            show musician shy
            musician "...It wasn't that cold."
            naomi blush "(Kirako's pretending not to look.)"
        else:
            show musician shy
            musician "You were pale. Are you alright now?"
            naomi relieved "I'm fine. How's our song?"
            show musician happy
            musician "Finished. I keep playing it anyway."
    elif not flag("musician_thirtieth_asked"):
        $ set_flag("musician_thirtieth_asked")
        if relationship_points["musician"] >= 6:
            show musician thinking
            if musician_concert_days() == 0:
                musician "Where will you be? Tonight."
            else:
                musician "Where will you be? On the thirtieth."
            naomi smirk "Carrying pudding, probably."
            show musician shy
            musician "...Somewhere I can see you?"
            naomi blush "..."
        else:
            show musician shy
            if musician_concert_days() == 0:
                musician "Will you be there? Tonight."
            else:
                musician "Will you be there? On the thirtieth."
            naomi smirk "I work here, Hideo."
            show musician happy
            musician "...Good."
    else:
        naomi relieved "(He's tapping on the table. He doesn't stop where he used to.)"
    return

# Hideo comes in for Tea on a day without Pudding
label casual_musician_tea:
    # Once the fans have found the cafe (after musician_4, until the show),
    # he comes for tea on purpose: no pudding means no fans
    $ musician_quiet_tea = 5 <= encounters["musician"] <= 9
    show musician shy with dissolve:
        xalign 0.5
    if musician_quiet_tea and flag("casual_musician_quiet_seen"):
        musician "Tea, please."
        naomi relieved "The corner table's free."
        show musician happy
        musician "...Thanks."
    elif musician_quiet_tea:
        $ set_flag("casual_musician_quiet_seen")
        musician "A tea, please."
        naomi troubled "Sorry, there's no pudding to-"
        show musician shy2
        musician "I know. I saw the menu."
        naomi surprised "You came in for tea?"
        show musician shy
        musician "...It's quieter."
        naomi thinking "(No pudding. No fans.)"
        naomi troubled "(He gave up his favourite for a quiet seat.)"
    elif flag("casual_musician_tea_seen"):
        musician "...Tea again?"
        naomi blush "Tea again."
    else:
        $ set_flag("casual_musician_tea_seen")
        musician "Pudding, pl-"
        naomi troubled "Sorry, there's no pudding today."
        show musician surprised
        musician "..."
        naomi relieved "How about some tea?"
    window hide
    show expression "images/cafe/Tea.png" as tea zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    if musician_quiet_tea:
        show musician happy
        if encounters["musician"] >= 6:
            musician "That part you hummed. Could you do it again?"
            naomi sleepy "Hm, hm-hm..."
            naomi relieved "(He's writing it down.)"
        else:
            naomi relieved "(He's staying longer than usual.)"
    else:
        show musician shy2
        musician "...Thanks."
        naomi thinking "(He looks a little lost without his pudding.)"
        naomi thinking "(I should put it back on the menu.)"
    hide musician
    hide tea
    with dissolve
    return

label casual_doctor:
    "Dr. Yumoto drops in on his way from the hospital."
    return

label casual_merchant:
    show cafetableright zorder 3.0
    if encounters["merchant"] == 2:
        call merchant_2
        return
    if encounters["merchant"] == 4:
        call merchant_cafe_waiting
        return
    # Mr Harris only thanks him once
    if 5 <= encounters["merchant"] <= 7 and not flag("merchant_harris_seen"):
        $ set_flag("merchant_harris_seen")
        call merchant_cafe_busy
        return

    $ order = visit_reason.get("merchant", "Coffee")
    show merchant frownside with dissolve:
        xalign 0.5
    if order == "Steak":
        merchant "The steak."
    else:
        merchant "A coffee."
    naomi happy "Coming right up."
    window hide
    show expression ("images/cafe/" + order + ".png") as order_dish zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause

    if merchant_ending:
        call merchant_chat_after_dance
    elif merchant_event:
        call merchant_chat_before_dance
    elif encounters["merchant"] == 11:
        call merchant_chat_after_visit
    elif encounters["merchant"] <= 3:
        call merchant_chat_office_hint
    else:
        $ merchant_chat = next_merchant_chat()
        call expression merchant_chat

    hide merchant
    hide order_dish
    with dissolve
    return

# --- Yujiro's casual chats: key moments ---
# After merchant_2, before she visits the office
label merchant_chat_office_hint:
    naomi thinking "In the area again?"
    show merchant frown
    merchant "I had business nearby."
    show merchant frownside
    merchant "You haven't come by the office."
    naomi surprised "(Is that why he's here?)"
    return

# After his father's visit (keep path), or after the recipe is sold
label merchant_chat_after_visit:
    if flag("merchant_sold_recipe"):
        merchant "The dining hall in Ginza is serving your steak."
        naomi relieved "Is it popular?"
        show merchant frownside
        merchant "Very."
        show merchant resigned
        merchant "...It's not the same."
    else:
        merchant "The old man asked how the café is doing."
        naomi surprised "The president did?"
        show merchant frown
        merchant "He'll ask every week, until the three months are up."
        show merchant happy
        merchant "I told him to come and see."
    return

# Before the dance
label merchant_chat_before_dance:
    merchant "Saturday."
    naomi happy "I haven't forgotten."
    show merchant frown
    merchant "I didn't come to remind you."
    naomi smirk "Then why did you come?"
    show merchant thinkingside
    merchant "...The food."
    return

# After the dance. No points. The first visit asks about the dance, unless they've already
# met at the office. Then each scene plays once, and his usual chats come back
label merchant_chat_after_dance:
    if not flag("merchant_after_dance_met"):
        if flag("merchant_will_ask"):
            $ set_flag("merchant_after_dance_met")
            naomi smirk "Business nearby?"
            show merchant frown
            merchant "No. Have you been dizzy again?"
            naomi relieved "Not once."
            show merchant frownside
            merchant "Sit down anyway."
            naomi smirk "I'm working."
            show merchant resigned
            merchant "...Then I'll stay until you're done."
            naomi blush "..."
        else:
            call merchant_first_after_dance
        if not flag("merchant_delivery_told"):
            call merchant_chat_delivery
    elif flag("merchant_will_say_so") and not flag("merchant_said_so"):
        # "I'll do that next time." (merchant_dance)
        $ set_flag("merchant_said_so")
        naomi smirk "Business nearby?"
        show merchant frown
        merchant "No. I wanted to see you."
        naomi surprised "..."
        show merchant thinkingside
        merchant "I said I'd say so next time."
    elif flag("merchant_will_ask") and not flag("merchant_not_yet_seen"):
        $ set_flag("merchant_not_yet_seen")
        naomi blush "(He hasn't asked again.)"
        show merchant thinkingside
        merchant "Not yet."
        naomi surprised "(I didn't say anything!)"
    elif flag("merchant_danced") and not flag("merchant_will_ask") and not flag("merchant_good_night_seen"):
        $ set_flag("merchant_good_night_seen")
        naomi thinking "What were you going to say? That night."
        show merchant surprised
        merchant "..."
        show merchant thinkingside
        merchant "Good night."
        naomi smirk "You said that, too."
    elif calendar_today() == LAST_DAY - 1:
        show merchant frownside
        merchant "Tomorrow. Don't forget."
        naomi relieved "I won't."
    else:
        $ merchant_chat = next_merchant_chat()
        call expression merchant_chat
    return

# He asks her to be there when the wheel arrives (merchant_12)
label merchant_chat_delivery:
    $ set_flag("merchant_delivery_told")
    $ mark_calendar("yujiro_visit", LAST_DAY)
    show merchant thinking
    if calendar_today() == LAST_DAY - 1:
        merchant "Endo is sending something. It arrives tomorrow."
    else:
        merchant "Endo is sending something. It arrives on the thirty-first."
    naomi troubled "That's my last day."
    show merchant frownside
    merchant "I know."
    show merchant frown
    merchant "Come by the office. I want you to be there for it."
    naomi blush "...I'll be there."
    return

# --- Yujiro's casual chats: shuffled (see next_merchant_chat) ---
label merchant_chat_time:
    show merchant thinkingside
    merchant "Forty minutes."
    naomi surprised "Sorry?"
    show merchant thinking
    merchant "That couple. They finished eating forty minutes ago."
    naomi troubled "Should I ask them to leave?"
    show merchant happy
    merchant "No. That's what I want to see."
    return

label merchant_chat_seat:
    show kirako wink with moveinleft:
        xalign 0.1
    show merchant frown:
        linear 0.5 xalign 0.8
    kirako "Your usual seat, Director?"
    merchant "I don't have a usual seat."
    kirako "Of course not, dear."
    hide kirako with moveoutleft
    show merchant frown:
        linear 0.5 xalign 0.5
    naomi smirk "(He always sits there.)"
    return

label merchant_chat_cat:
    show merchant frown
    merchant "There's a cat on my chair."
    naomi smirk "I think it's his chair."
    cat "Meow."
    show merchant resigned
    merchant "..."
    naomi happy "(He moved to the next one.)"
    return

label merchant_chat_work:
    naomi thinking "You brought your paperwork?"
    show merchant frown
    merchant "It's quieter here."
    customer "Two coffees, please!"
    if flag("merchant_sold_recipe"):
        customer "And a cake!"
    else:
        customer "And a steak!"
    naomi smirk "Is it?"
    show merchant thinkingside
    merchant "..."
    return

label merchant_chat_taste:
    show merchant thinking
    merchant "Hm."
    if get_stage("merchant") >= 2:
        merchant "It tastes better."
        naomi thinking "It's the same as always."
        show merchant surprised
        merchant "..."
        show merchant thinkingside
        merchant "Is it."
    else:
        merchant "Same as always."
        naomi smirk "Is that a compliment?"
        show merchant frownside
        merchant "It's an observation."
    return


# ============================================
# KIRAKO SCENES
# ============================================

# Kirako sees the café full of theatre fans (after musician_3)
label kirako_theatre_talk:
    # "Every table": the theatre crowd fills the cafe
    if cafe_customers < 5:
        show bg caferight_busy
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
    $ change_cafe_health(CAFE_GOOD_NEWS)
    return

# Naomi tells Kirako about the move, right after Kirako tries the steak
# (called from unlock_steak, with Kirako and the table already showing)
label kirako_move_talk:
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
    $ write_memory("Maachan ran off, and the room began to spin. Why?")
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
    $ open_place("hospital", "Hospital, Ginza")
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


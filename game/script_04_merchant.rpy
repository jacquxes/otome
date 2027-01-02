label office_bldg:

    $ visit_place("office")

    scene bg office:
        xalign 0.8 yalign 0.0

    # The wheel is delivered on her last day. merchant_12 ends the game.
    if merchant_ending == True and totaldays == 0:
        jump merchant_12
    if totaldays == 0:
        jump office_ending

    $ merchant_next = get_merchant_action()
    if merchant_next:
        call expression merchant_next from _call_merchant_encounter
    else:
        call merchant_office_default

    $ timeslot -= 1

    # On weekends, back to the weekend menu that called this
    if dayofweeknumber > 5:
        return

    if timeslot == 1:
        naomi thinking "(Where should I go next?)"
        jump ginza_small
    if timeslot < 1:
        naomi relieved "I'll head home now."
        jump evening_time

# Plays when no office scene is due
label merchant_office_default:
    if encounters["merchant"] == 4:
        call merchant_office_waiting
        return
    if encounters["merchant"] == 9:
        call merchant_office_unavailable
        return
    if encounters["merchant"] == 10:
        call merchant_office_before_visit
        return
    # He can still ask her to the dance (see merchant_11_condition)
    if (encounters["merchant"] == 11 and not flag("merchant_endo_heard")
            and not flag("merchant_roof_hint_seen") and calendar_today() <= 27):
        call merchant_office_roof
        return

    $ guy_display = True
    call merchant_task_intro
    if merchant_ending and not flag("merchant_delivery_told"):
        # First visit after the dance (merchant_task_intro asks about the dance first)
        call office_delivery
    else:
        $ office_task = next_merchant_task()
        call expression office_task
    call merchant_task_end
    $ guy_display = False
    hide office_table
    show bg office:
        linear 2.0 xalign 0.8 yalign 0.0 zoom 1.0
    return

label merchant_task_intro:
    show merchant frownside:
        xalign 0.65 yalign 0.23 zoom 0.3
    show office_table:
        xalign 0.8 yalign 1.0 zoom 0.5

    if get_stage("merchant") <= 1:
        naomi thinking "(He's buried in paperwork again.)"
        naomi troubled "Um... Yujiro?"
    elif get_stage("merchant") <= 3:
        naomi happy "(He's already working. As usual.)"
        naomi happy "Good morning!"
    else:
        naomi relieved "(He looks so focused...)"
        naomi blush "(...I shouldn't stare.)"

    show bg office:
        linear 2.0 xalign 0.8 yalign 0.0 zoom 2.0
    show office_table:
        linear 2.0 xalign 0.8 ypos 2.1 zoom 1.1
    show merchant frown:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    pause 2.0

    if merchant_ending and not flag("merchant_after_dance_met"):
        # They haven't met since the dance
        call merchant_office_after_dance
        return

    if get_stage("merchant") <= 1:
        merchant "You're here."
        show merchant frownside
        merchant "Sit. I need your opinion."
    elif get_stage("merchant") <= 3:
        show merchant thinking
        merchant "Right on time."
        merchant "Take a look at this."
    else:
        show merchant surprised
        merchant "Naomi."
        show merchant happy
        merchant "I was waiting for you."
        naomi blush "..."
    return

# First time they meet after the dance, at the office. No points
# (the café version is merchant_chat_after_dance)
label merchant_office_after_dance:
    if flag("merchant_will_ask"):
        $ set_flag("merchant_after_dance_met")
        show merchant surprised
        merchant "Naomi. Should you be up?"
        naomi troubled "It was one dizzy spell."
        show merchant frownside
        merchant "Sit."
        naomi smirk "Another request?"
        show merchant resigned
        merchant "...Yes."
    else:
        call merchant_first_after_dance
    return

# First time they meet after the dance, if she had no dizzy spell. Café and office
label merchant_first_after_dance:
    $ set_flag("merchant_after_dance_met")
    if flag("merchant_danced"):
        naomi troubled "How's your foot?"
        show merchant frownside
        merchant "It still works."
        naomi thinking "(Was that a joke?)"
    else:
        show merchant thinkingside
        merchant "You don't dance."
        naomi thinking "You didn't ask."
        show merchant surprised
        merchant "..."
        show merchant resigned
        merchant "...No. I didn't."
    return

label merchant_task_end:
    if get_stage("merchant") <= 1:
        show merchant frownside
        merchant "Leave the rest to me."
        hide merchant with dissolve
    elif get_stage("merchant") <= 3:
        show merchant thinking
        merchant "Good. That's settled."
        show merchant frown
        merchant "Stay a while, if you're not busy."
        naomi relieved "(We worked in silence for a while. It was nice.)"
        hide merchant with dissolve
    else:
        window hide
        show coffee zorder 3.0:
            xalign 0.5 ypos 0.7 zpos 0 zoom 0.5
            easein 1.0 ypos 0.7 zpos 400
        pause
        naomi surprised "Coffee? For me?"
        show merchant frownside
        merchant "You're always the one serving it."
        naomi blush "..."
        naomi relieved "Thank you."
        hide merchant
        hide coffee
        with dissolve
    return

label office_task_floor:
    if flag("office_task_floor_seen"):
        merchant "The window seats are in the plans."
        naomi happy "Already?"
        show merchant frownside
        merchant "I don't like waiting."
        return
    $ set_flag("office_task_floor_seen")
    merchant "Plans for the fourth floor."
    naomi thinking "The café is... here, by the stairs?"
    show merchant frownside
    merchant "Customers pass it on the way to the roof."
    naomi troubled "But they'll be tired from the climb."
    naomi happy "What about by the window? They could look out over Asakusa."
    show merchant thinking
    merchant "Window seats cost more."
    naomi smirk "And people will stay longer."
    show merchant thinkingside
    merchant "...Hm. Fine."
    return

label office_task_tableware:
    if flag("office_task_tableware_seen"):
        merchant "The new cups arrived."
        naomi happy "They're perfect. Simple, and they won't break easily."
        show merchant thinking
        merchant "Cheaper, too."
        return
    $ set_flag("office_task_tableware_seen")
    merchant "Samples from the supplier."
    naomi surprised "These cups have gold rims..."
    show merchant frownside
    merchant "Imported. My staff chose them."
    naomi troubled "Customers might be afraid to drink from them."
    show merchant surprised
    merchant "Afraid?"
    naomi thinking "People come to Asakusa to relax, not to worry about breaking things."
    show merchant resigned
    merchant "...Something sturdier, then."
    return

label office_task_prices:
    if flag("office_task_prices_seen"):
        merchant "I checked the cafés on your street."
        show merchant thinkingside
        merchant "Our prices are fair now."
        naomi smirk "You went yourself?"
        show merchant frown
        merchant "...I was in the area."
        return
    $ set_flag("office_task_prices_seen")
    merchant "The price list."
    naomi surprised "That much for a coffee?!"
    show merchant frownside
    merchant "That's what we charge in Ginza."
    naomi troubled "Nobody in Asakusa will pay that."
    naomi thinking "Families come here to enjoy a day out, not to spend a week's wages."
    show merchant thinkingside
    merchant "..."
    merchant "Then we'll sell more, for less."
    return

label office_task_hours:
    if flag("office_task_hours_seen"):
        merchant "I've added evening staff to the plans."
        naomi happy "For the theatre crowd?"
        show merchant thinking
        merchant "For the theatre crowd."
        return
    $ set_flag("office_task_hours_seen")
    merchant "Opening hours. The store closes at six."
    naomi thinking "The theatres let out later than that."
    naomi happy "That's when everyone looks for somewhere to eat."
    show merchant surprised
    merchant "You've been watching the theatres?"
    naomi smirk "You told me to learn the neighbourhood."
    show merchant thinking
    merchant "...The café stays open later, then."
    return

# After the dance: he asks her to be there when the wheel arrives (merchant_12)
label office_delivery:
    $ set_flag("merchant_delivery_told")
    $ mark_calendar("yujiro_visit", LAST_DAY)
    merchant "Endo has seen the plans."
    naomi happy "And?"
    show merchant thinking
    if calendar_today() == LAST_DAY - 1:
        merchant "He's sending something. It arrives tomorrow."
    else:
        merchant "He's sending something. It arrives on the thirty-first."
    naomi troubled "That's my last day."
    show merchant frownside
    merchant "I know."
    show merchant frown
    merchant "Come by the office. I want you to be here for it."
    naomi blush "...I'll be here."
    return

label office_task_roof:
    if flag("merchant_setback_seen") and not flag("merchant_endo_met"):
        merchant "The roof is on hold."
        show merchant resigned
        merchant "...Don't ask."
        return
    if flag("merchant_setback_seen") and flag("merchant_endo_met"):
        if flag("office_task_roof_wait_seen"):
            merchant "Endo wants the roof measured again."
            naomi happy "I'll read out the numbers."
            return
        $ set_flag("office_task_roof_wait_seen")
        if calendar_today() == LAST_DAY - 1:
            merchant "The roof can wait until tomorrow."
        else:
            merchant "The roof can wait until the thirty-first."
        show merchant resigned
        merchant "...So can I."
        return
    if flag("office_task_roof_seen"):
        merchant "The carousel is in the plans."
        naomi happy "The happy-looking one?"
        show merchant frownside
        merchant "...The happy-looking one."
        return
    $ set_flag("office_task_roof_seen")
    merchant "Quotes for the rooftop rides."
    naomi happy "A carousel!"
    show merchant frownside
    merchant "This one is the cheapest."
    naomi troubled "The horses look so... sad."
    show merchant surprised
    merchant "Sad?"
    naomi thinking "Children will remember this. It should be a happy memory."
    show merchant resigned
    merchant "..."
    merchant "The second one, then."
    return

# Office visit between merchant_8 and merchant_9
label merchant_office_unavailable:
    show staff happy:
        xalign 0.6 zoom 1.5 yalign 0.1
    if not flag("merchant_unavailable_seen"):
        $ set_flag("merchant_unavailable_seen")
        staff "Oh, miss. Good morning."
        staff "I'm afraid the director isn't seeing anyone today."
        naomi troubled "Is he alright?"
        staff "He's been in with the president every day this week."
        staff "Whatever it is, he hasn't said a word about it."
        if merchant_offer_asked:
            naomi troubled "(The offer...)"
        else:
            naomi troubled "(The president liked the steak. So why...)"
    else:
        staff "I'm sorry, miss. The director still isn't available to meet."
        naomi troubled "I see..."

    naomi thinking "(He said he'd come by the café.)"
    naomi thinking "(If the steak's on the menu, he might.)"
    hide staff with dissolve
    return

# Office visit between merchant_9 and merchant_10
label merchant_office_before_visit:
    show merchant frown with dissolve:
        xalign 0.5 yalign 0.0
    merchant "The old man agreed to come."
    naomi surprised "Really?"
    show merchant frownside
    merchant "Keep the steak on the menu."
    naomi happy "I'll be ready."
    hide merchant with dissolve
    return

label merchant_0:
    $ encounters["merchant"] += 1
    $ unlocked_chars.append("merchant")
    scene bg dept:
        xalign 0.5 yalign 0.6 zoom 1.5
    $ dept_name = "Staff"
    $ merchant_name = "???"
    show merchant scowlside:
        xalign 0.55 yalign 1.0 zoom 0.5
    show staff cry:
        xalign 0.75 yalign 1.1 zoom 0.5
    merchant "Make sure this doesn't happen again!"
    show merchant frownside:
        xalign 0.55 yalign 1.0 zoom 0.5
    staff "I understand, sir. I apologise for troubling you."
    show merchant scowlside:
        xalign 0.55 yalign 1.0 zoom 0.5
    merchant "You- (inaudible)"
    show merchant frownside:
        xalign 0.55 yalign 1.0 zoom 0.5
    staff "*sniff* I- (inaudible)"
    naomi troubled "He's making her cry..."
    menu:
        "Intervene":
            show bg dept:
                xalign 0.5 yalign 0.6 zoom 1.5 
                easein 2.0 xalign 0.6 yalign 0.75 zoom 3.0
            show merchant scowlside:
                xalign 0.55 yalign 1.0 zoom 0.5
                easein 2.0 xalign 0.30 zoom 1.0 ypos 1.1
            show staff cry:
                xalign 0.75 yalign 1.1 zoom 0.5
                easein 2.0 xalign 0.8 ypos 1.3 zoom 1.0
            pause
            $ merchant_choice += 1
            naomi angry "Mister, please stop. You're making her cry."
            show merchant surprised:
                xalign 0.30 zoom 1.0 ypos 1.1
            merchant "..."
            show staff happy:
                xalign 0.8 ypos 1.3
            staff "Don't worry about me, miss."
            naomi angry "Just because you're a customer doesn't give you the right to treat her like this!"
            show merchant resigned:
                xalign 0.30 zoom 1.0 ypos 1.1
            merchant "..."
            show staff cry:
                xalign 0.8 ypos 1.3
            staff "I'm afraid there's a misunderstanding, miss."
            naomi thinking "You should be ashamed of yourself!"
            show merchant scowlside:
                xalign 0.30 zoom 1.0 ypos 1.1
            merchant "...We'll discuss this later."
            show merchant frownside:
                xzoom -1.0
                easeout 3.0 xpos -1.0 ypos 2.0 zoom 3.0 blur 5.0
            staff "Director!"
            $ merchant_name = "Director"
            naomi surprised "(Director?)"
            show staff happy:
                easein 1.0 xalign 0.5 zoom 1.0
            staff "Thank you for your concern, miss."
            staff "Our director is stern, but he means well."
            naomi angry "If he means well, he shouldn't be so harsh!"
            show staff cry:
                xalign 0.5 zoom 1.0
            staff "It was my fault for making him worry." 
            staff "I hope you will forgive him."
            naomi troubled "..."
            show staff happy:
                xalign 0.5 zoom 1.0
            staff "I appreciate your kindness in speaking up for me."
            staff "Please enjoy the rest of your visit."
            show staff happy:
                xzoom -1.0
            # show dept_clothes:
            #     xalign 1.785 ypos 0.098 zoom 1.0 alpha 0.75
            staff "Now if you would excuse me..."
            hide staff with moveoutright
            naomi thinking "(I guess it was the right thing to do? Oh well.)"
            $ write_note("merchant", "Told a man at the department store to stop shouting at his staff. He's the director.")
            hide staff
            # hide dept_clothes
            hide naomi
            show bg dept:
                easein 2.0 xalign 0.5 yalign 0.5 zoom 1.0
            pause
            jump dept_only
        "Observe":
            staff "I'm sorry I made you worry, director."
            $ merchant_name = "Director"
            show merchant resigned:
                xalign 0.55 yalign 1.0 zoom 0.5
            merchant "...Be more careful next time."
            show staff cry:
                xalign 0.75 yalign 1.1 zoom 0.5
                xzoom -1.0
                easeout 5.0 xpos 2.0
            show merchant frownside zorder 2.0:
                xalign 0.55 yalign 1.0 zoom 0.5
                xzoom -1.0
                easeout 5.0 xpos -0.8 ypos 2.0 zoom 3.0 blur 5.0
            show dept_clothes:
                xalign 1.4 yalign 2.0 zoom 0.755 alpha 0.75
            pause
            naomi surprised "(I thought he was a customer.)"
            naomi thinking "(Still, he shouldn't be so harsh with his staff...)"
            $ write_note("merchant", "Saw the director of the department store make one of his staff cry. Didn't step in.")
            window hide
            hide dept_clothes
            hide merchant
            hide staff
            show bg dept:
                easein 2.0 xalign 0.5 yalign 0.5 zoom 1.0
            pause
            jump dept_only

label merchant_1:
    show cafetableright zorder 3.0
    $ guy_display = True
    show merchant frownside with dissolve:
        xalign 0.5
    merchant "Hm, same menu."
    naomi thinking "(Same..?)"
    show merchant scowlside
    merchant "A coffee please."
    naomi happy "One coffee. Please wait a mo-"
    naomi angry "(It's the department store guy!)"
    show merchant frown
    if merchant_choice == 0:
        menu:
            merchant "...Something the matter?"
            "It's nothing":
                $ write_note("merchant", "The director from the department store came by for a coffee. Didn't ask him about what happened at the store.")
                naomi thinking "It's nothing, please excuse me."
                merchant "Hm."
                naomi troubled "Here's your coffee."
            "Actually...":
                naomi troubled "Actually... I saw you talking to your staff at the department store."
                show merchant surprised
                naomi troubled "I couldn't help but think you were being pretty harsh to her..."
                show merchant thinkingside
                merchant "That incident."
                show merchant resigned
                merchant "I told her before not to carry too many things down the stairs!"
                show merchant scowlside
                merchant "She could have tripped and injured herself!"
                naomi surprised "(So he was worried for her!)"
                naomi thinking "Still, did you really need to make her cry?"
                show merchant surprised
                merchant "..."
                $ add_point("merchant")
                $ write_note("merchant", "Asked the director why he shouted at his staff. He was worried she'd get hurt. He's going to talk to her.", True)
                show merchant thinkingside
                merchant "I could have handled it better."
                show merchant thinking
                merchant "..."
                show merchant resigned
                show screen merchant_sign
                merchant "I will talk to her about it."
                naomi happy "Glad to hear that!"
                show merchant thinkingside
                merchant "Hm."
                naomi happy "Here's your coffee."
    elif merchant_choice == 1:
        merchant "Oh it's you. The meddlesome girl."
        naomi troubled "Sorry, I shouldn't have jumped to conclusions back there."
        show merchant thinkingside
        merchant "..."
        show merchant frownside
        merchant "No, you were right. I shouldn't have lashed out at my staff."
        show merchant frownside
        naomi troubled "..."
        show merchant frown
        naomi troubled "What was that all about, anyway?"
        show merchant resigned
        merchant "She was carrying too many things down the stairs." 
        show merchant scowlside
        merchant "She could have tripped and injured herself!"
        naomi surprised "(So he was worried for her!)"
        naomi troubled "Still, you didn't need to be so harsh."
        show merchant frown
        merchant "..."
        show merchant resigned
        merchant "I had apologised to her for my conduct."
        show merchant scowlside
        show screen merchant_sign
        merchant "Consider your meddling appreciated."
        $ add_point("merchant")
        $ write_note("merchant", "The director apologised to his staff. He called me meddlesome. I think it was a thank you.", True)
        show merchant frownside
        naomi thinking "(...is that his way of saying thanks?)"
        show merchant frown
        merchant "Hm."
        naomi happy "Here's your coffee."
    window hide
    image coffee = "images/cafe/Coffee.webp"
    show coffee zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    merchant "Hm. Tastes the same too."
    naomi angry "What do you mean?"
    show merchant surprised
    naomi surprised "(Oops, I said that out loud.)"
    show merchant frownside
    merchant "..."
    show merchant scowlside
    merchant "Coffee, tea, a few cakes. Every cafe on this street has the same menu."
    show merchant resigned
    merchant "All vying for the same customers too."
    naomi troubled "..."
    naomi thinking "Same could be said of department stores too."
    show merchant surprised
    merchant "What do you mean?"
    naomi troubled "..."
    naomi troubled "It's just shopping. There isn't much else to stay for."
    show merchant frownside
    merchant "Hm."
    show merchant frown
    merchant "Thanks for the coffee."
    hide merchant
    hide coffee
    with dissolve
    naomi troubled "Was that rude of me?"
    naomi angry "But he was rude first."
    naomi thinking "He wasn't wrong, though."
    naomi troubled "This cafe needs something different to stand out."
    return

# Second visit to cafe
label merchant_2:
    $ encounters["merchant"] += 1
    show merchant frown with dissolve:
        xalign 0.5
    merchant "A coffee."
    naomi surprised "You're back."
    show merchant scowlside
    merchant "...Just happened to be in the area."
    window hide
    show coffee zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    naomi relieved "Here you go!"
    show merchant frownside
    merchant "..."
    show merchant resigned
    merchant "You were right."
    naomi thinking "What about?"
    show merchant frown
    merchant "About the customers."
    merchant "I stood at the entrance for an afternoon."
    show merchant scowlside
    merchant "Most shoppers leave within an hour."
    naomi troubled "..."
    show merchant frown
    naomi pain "You were right too, about the menu."
    naomi troubled "We need something different to stand out among the other cafes here."
    show merchant thinking
    merchant "Hmm."
    merchant "What's your name?"
    naomi troubled "Eh? Uh... Naomi?"
    show merchant happy
    merchant "Naomi, I have a proposal for you."
    naomi surprised "A proposal?"
    show merchant frownside
    merchant "But not here."
    show merchant frown
    merchant "My card."
    window hide
    show merchant_namecard zorder 3.0:
        xalign 0.5 yalign 0.5 zpos 0 zoom 0.2
        easein 1.0 yalign 0.6 zpos 800
    pause
    show merchant_namecard_front zorder 3.0:
        xalign 0.5 yalign 0.5
    naomi thinking "(A name card...)"
    naomi thinking "Fujiya Apparel, Ginza. Director..."
    naomi surprised "Fujiya Yujiro?"
    hide merchant_namecard_front
    hide merchant_namecard with moveoutbottom
    $ inventory.update({"namecard":["Fujiya Yujiro's name card. Director, Fujiya Apparel, Ginza."]})
    $ merchant_name = "Yujiro"
    $ unlock_off_bldg = True
    show merchant frownside
    merchant "Just Yujiro will do."
    image merchant glitched0:
        glitch("merchant frownside")
        pause 0.1
        glitch("merchant frownside",offset=60,randomkey=None)
        pause 0.1
        glitch("merchant frownside")
        pause 0.1
        "merchant frownside"
    show merchant glitched0
    $ write_note("merchant", "The director came back. His name's Yujiro. He gave me his card, and says he has a proposal for me.")
    pause 0.5
    merchant "Come by my office and we'll discuss it."
    hide merchant
    hide coffee
    with dissolve
    naomi troubled "..."
    naomi troubled "I wonder what he wants to discuss."
    naomi thinking "I guess I can drop by when I'm in the area."
    show kirako pout
    kirako "Did I hear someone say proposal?"
    naomi blush "Not that kind of proposal!"
    show kirako angry
    kirako "Who's harassing you? I'll give them a piece of my mind!"
    naomi pain "..."
    $ open_place("office", "Office")
    return

# First visit to office, courage 0-1
label merchant_3:
    $ encounters["merchant"] += 1
    show merchant scowlside:
        xalign 0.65 yalign 0.23 zoom 0.3
    show staff cry:
        xalign 0.75 yalign 0.28 zoom 0.3
    image office_table = "images/merchant/office_table.webp"
    show office_table:
        xalign 0.8 yalign 1.0 zoom 0.5
    naomi thinking "(Fujiya... This should be it.)"
    merchant "This is not good enough to be shown to the company president."
    naomi troubled "(Is he being harsh on his staff again?)"
    if relationship_points["merchant"] < 1:
        merchant "There is no mention about what we plan to have."
        merchant "Did we not discuss this in detail?"
        show merchant frownside:
            xalign 0.65 yalign 0.23 zoom 0.3
        staff "I apologise for my oversight. I will add it in."
        show merchant resigned:
            xalign 0.65 yalign 0.23 zoom 0.3
        merchant "Please do."
        show staff cry:
            xzoom -1.0
            linear 0.75 xalign 0.85
            easeout 2.0 xpos 1.3 ypos 0.2 zoom 1.0
    else:
        merchant "There is no-"
        show merchant scowlfront:
            xalign 0.65 yalign 0.23 zoom 0.3
        merchant "..."
        show merchant resigned:
            xalign 0.65 yalign 0.23 zoom 0.3
        merchant "Sorry."
        show merchant scowlside:
            xalign 0.65 yalign 0.23 zoom 0.3
        merchant "I meant to say, the structure is good but it needs more detail."
        show merchant resigned:
            xalign 0.65 yalign 0.23 zoom 0.3
        merchant "Please adjust it."
        show staff happy:
            xalign 0.75 yalign 0.28 zoom 0.3
        staff "Yes, sir. Right away!"
        show staff happy:
            xzoom -1.0
            linear 0.75 xalign 0.85
            easeout 2.0 xpos 1.3 ypos 0.2 zoom 1.0
    show merchant frown:
        xalign 0.65 yalign 0.23 zoom 0.3
    show merchant scowlfront:
        xzoom -1.0
    merchant "You came."
    show merchant frown:
        xzoom 1.0
    show bg office:
        linear 2.0 xalign 0.8 yalign 0.0 zoom 2.0
    show office_table:
        linear 2.0 xalign 0.8 ypos 2.1 zoom 1.1
    show merchant frown:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    naomi surprised "Um."
    $ guy_display = True
    merchant "The company president wants to build a new store in Asakusa."
    naomi surprised "In Asakusa?"
    show merchant thinkingside
    merchant "My father."
    merchant "He's left the project to me."
    naomi thinking "That's a big responsibility."
    show merchant resigned
    merchant "..."
    show merchant frown
    merchant "It's expected."
    show merchant thinkingside
    merchant "But Ginza and Asakusa are different."
    merchant "In Ginza, people come to look."
    show merchant scowlside
    merchant "In Asakusa, I can't tell what they come for."
    naomi happy "They come to have fun."
    show merchant surprised
    merchant "..."
    naomi thinking "They watch a show, they eat, they walk around."
    naomi relieved "Nobody comes to Asakusa to be quiet."
    show merchant thinking
    merchant "Hm."
    merchant "So here's my proposal."
    show merchant frown
    merchant "We move the Cafe Diamond into the store."
    naomi surprised "Cafe Diamond? In a department store?"
    show merchant scowlside
    merchant "In exchange, I want you to give me information about the neighbourhood."
    merchant "What people want. What they do. What they pay for."
    naomi troubled "But, why me?"
    show merchant frown
    merchant "You know the neighbourhood."
    show merchant frownside
    merchant "...And you're not afraid to tell me when I'm wrong."
    naomi blush "..."
    show merchant frown
    merchant "Well? Can you do it?"
    naomi thinking "(If the cafe moves into the store... It would save the cafe.)"
    naomi troubled "(But I'm worried he'll be harsh with me.)"
    menu:
        naomi thinking "(What should I say?)"
        "Agree":
            $ write_note("merchant", "Said I'd help Yujiro with the new store. Cafe Diamond could be moving in.")
            naomi happy "Alright. I'll help."
        "Set a condition":
            $ add_point("merchant")
            $ write_note("merchant", "Said I'd help Yujiro with the new store, if he's gentler with his staff. He'll do his best.", True)
            naomi thinking "On one condition."
            show merchant surprised
            naomi troubled "From what I've observed, you're pretty harsh on your staff."
            naomi thinking "I know you care a lot."
            naomi troubled "But if you could be more gentle..."
            show merchant thinking
            merchant "..."
            show merchant resigned
            merchant "I see."
            show merchant thinkingside
            merchant "You're right, I can be pretty harsh."
            show merchant resigned
            show screen merchant_sign
            merchant "I'll do my best."
            naomi relieved "Alright. I'll help."
    show merchant thinking
    merchant "One more thing."
    show merchant frown
    merchant "The cafe needs to serve something different."
    show merchant frownside
    merchant "Something that foreign guests can recognise."
    show merchant frown
    merchant "But locals can still eat it and feel at home."
    naomi troubled "Something for both foreign guests and locals..."
    show merchant happy
    merchant "Put that dish on the menu. Then we have a deal."
    naomi happy "Challenge accepted."
    $ set_flag("merchant_new_dish")
    staff "Director!"
    show merchant frownside
    merchant "I have to attend to something."
    show merchant frown
    merchant "I'll see you at the cafe."
    naomi smirk "We'll have that dish ready then."
    show merchant happy
    merchant "Good."
    hide merchant with dissolve
    naomi troubled "A dish for both foreign and local guests."
    $ announce_recipe()
    naomi thinking "I'll need to borrow the kitchen back at the cafe."
    return

# Office visit after merchant_3, before the steak is served
label merchant_office_waiting:
    show merchant frown with dissolve:
        xalign 0.5 yalign 0.0
    merchant "You're here."
    naomi troubled "I thought I'd drop by."
    naomi thinking "See if you needed my help."
    merchant "The dish?"
    if "Steak" not in unlocked_menu:
        naomi troubled "I'm still working on it."
        show merchant frownside
        merchant "Then work on that first."
        naomi pain "(So bossy...)"
    else:
        naomi happy "It's ready! You just need to try it."
        show merchant thinking
        merchant "Then put it on the menu."
        show merchant frownside
        merchant "I'll come by and try it at the cafe."
        naomi thinking "(Right. I should add it to the menu.)"
    hide merchant with dissolve
    return

# Café visit after merchant_3, when Steak wasn't on today's menu
label merchant_cafe_waiting:
    show merchant frownside with dissolve:
        xalign 0.5
    merchant "A coffee."
    naomi happy "Coming right up."
    window hide
    show coffee zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    show merchant thinkingside
    merchant "Hm. Same menu."
    if "Steak" not in unlocked_menu:
        naomi troubled "I'm working on it!"
        show merchant frown
        merchant "Hm."
        naomi pain "(I need to try cooking something new.)"
    else:
        naomi surprised "(The steak! I forgot to put it on the menu.)"
        naomi troubled "(Next time he comes, I'll have it ready.)"
    hide merchant
    hide coffee
    with dissolve
    return

label merchant_4:
    show cafetableright zorder 3.0
    $ guy_display = True
    show merchant frownside with dissolve:
        xalign 0.5
    merchant "A coffee."
    naomi smirk "Not today."
    show merchant surprised
    naomi happy "A dish for both foreign and local guests."
    window hide
    image steak = "images/cafe/Steak.webp"
    show steak zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    show merchant thinking
    merchant "Steak."
    show merchant frown
    merchant "For locals?"
    naomi happy "Give it a try."
    show merchant frownside
    merchant "..."
    naomi smirk "Well?"
    show merchant thinkingside
    merchant "...Soy sauce."
    naomi relieved "Yes, like the beef hotpot down the road."
    show merchant frownside
    merchant "A foreign guest would recognise it."
    show merchant frown
    merchant "A local would feel at home."
    menu:
        naomi thinking "(What should I ask him?)"
        "Is it good enough?":
            $ write_note("merchant", "Made Yujiro a steak with soy sauce. He says it's what he asked for.")
            naomi surprised "So... is it good enough?"
            show merchant happy
            merchant "It's what I asked for."
            naomi relieved "(He's happy with it!)"
        "Do you like it?":
            $ add_point("merchant")
            $ set_flag("merchant_asked_steak")
            $ write_note("merchant", "Asked Yujiro if he likes the steak. He didn't answer. He took another bite.", True)
            naomi thinking "But do you like it?"
            show merchant surprised
            merchant "...Me?"
            naomi smirk "You're the one eating it."
            show merchant frownside
            merchant "That's not what I came to decide."
            show merchant thinkingside
            merchant "..."
            show screen merchant_sign
            naomi surprised "(He took another bite.)"
            naomi smirk "(I'll take that as a yes.)"
    show merchant happy
    merchant "Come down to the office. We'll discuss the move."
    $ guy_display = False
    window hide
    hide merchant
    hide steak
    with dissolve
    naomi blush "I guess that means it passed!"
    return

label merchant_cafe_busy:
    # The steak brings people in, whatever the day was like before
    if cafe_customers < 5:
        show bg caferight_busy with dissolve
    $ change_cafe_health(CAFE_GOOD_NEWS)
    show merchant frownside zorder 2.0 with dissolve:
        xalign 0.5
    merchant "A coffee."
    window hide
    show coffee zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    naomi relieved "Enjoy!"
    customer "Steak here, please!"
    naomi happy "Got it!"
    naomi relieved "The steak has been popular."
    naomi thinking "We had foreign guests come by and order it, too."
    show merchant happy
    merchant "That's good."
    show stranger zorder 1.0 with dissolve:
        xpos 0.3 ypos 0.05 zoom 0.8
    show merchant surprised
    customer "Mr Fujiya? Thanks for the recommendation. The food was excellent!"
    merchant "...Mr Harris."
    show merchant thinkingside
    merchant "You're welcome."
    hide stranger with dissolve
    naomi surprised "(Recommendation?)"
    naomi blush "(Did he help to promote the cafe?)"
    show merchant scowlside
    merchant "Don't jump to wrong conclusions."
    show merchant resigned
    merchant "I'm gathering feedback on the cafe for my assessment, that's all."
    naomi smirk "Sure."
    hide merchant with dissolve
    hide coffee with dissolve
    return

label merchant_5:
    $ encounters["merchant"] += 1
    show merchant scowlside:
        xalign 0.65 yalign 0.23 zoom 0.3
    show staff happy:
        xalign 0.75 yalign 0.28 zoom 0.3
    image office_table = "images/merchant/office_table.webp"
    show office_table:
        xalign 0.8 yalign 1.0 zoom 0.5
    merchant "-by today."
    show merchant frown:
        xalign 0.65 yalign 0.23 zoom 0.3
    merchant "..."
    show merchant resigned:
        xalign 0.65 yalign 0.23 zoom 0.3
    merchant "That's all."
    show staff happy:
        xalign 0.75 yalign 0.28 zoom 0.3
    staff "I'll work on this right away!"
    show staff happy:
        xzoom -1.0
        linear 0.75 xalign 0.85
        easeout 2.0 xpos 1.3 ypos 0.2 zoom 1.0
    show merchant frown:
        xalign 0.65 yalign 0.23 zoom 0.3
    merchant "You came. Good."
    merchant "We have the move to discuss."
    show merchant frown:
        xzoom 1.0
    naomi happy "Coming!"
    show bg office:
        linear 2.0 xalign 0.8 yalign 0.0 zoom 2.0
    show office_table:
        linear 2.0 xalign 0.8 ypos 2.1 zoom 1.1
    show merchant scowlfront:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    $ guy_display = True
    merchant "The cafe will go on the fourth floor."
    merchant "Next to the dining hall."
    naomi happy "That's wonderful!"
    show merchant thinkingside
    merchant "But a cafe alone won't bring people up four floors."
    show merchant frown
    merchant "You said Asakusa people come to have fun."
    naomi thinking "I did."
    show merchant thinking
    merchant "Do you remember places your parents brought you to as a child?"
    show merchant frown
    naomi surprised "Eh?"
    naomi thinking "(How is this related to the department store?)"
    naomi troubled "Uh... I guess so."
    naomi thinking "When they were free they would take us to the park to play..."
    naomi happy "Oh! And once in a while we'd get to go to the amusement park as a treat."
    show merchant surprised
    merchant "Amusement park."
    show merchant thinking
    merchant "Tell me more about this amusement park."
    naomi surprised "(Has he not been before?)"
    naomi thinking "(I wonder what kind of childhood he had.)"
    menu:
        "Probe more":
            naomi troubled "Did your parents not bring you as a child?"
            show merchant surprised
            merchant "..."
            $ add_point("merchant")
            $ write_note("merchant", "Yujiro rarely got to go out and play as a boy. Told him all about the amusement park.", True)
            naomi surprised "Sorry, I shouldn't have asked something so personal!"
            show merchant resigned
            merchant "No, it's fine."
            merchant "I was the one who asked about your childhood first."
            show merchant frown
            show screen merchant_sign
            merchant "Well, to answer your question."
            show merchant frownside
            merchant "Taking over the business was the priority for my father."
            merchant "I rarely went out to play like other children."
            show merchant frown
            naomi troubled "..."
            show merchant resigned
            merchant "It's fine."
            show merchant frown
            merchant "Tell me about this amusement park."
            naomi relieved "Sure!"
        "Leave it":
            $ write_note("merchant", "Told Yujiro all about the amusement park, and the Ferris wheel.")
            naomi happy "Sure!"
    naomi happy "You can get on a ride, and it will take you high into the sky, round and round, or back and forth."
    naomi relieved "I rode the Ferris wheel with my mother and she was too scared to look down from the top!"
    naomi thinking "(...When was that, again?)"
    $ write_clue("memory", 3)
    show merchant happy
    merchant "Perfect."
    show merchant thinking
    merchant "I shall propose to have an amusement park in the department store."
    naomi surprised "Eh? How?"
    show merchant thinkingside
    merchant "We'll use the roof."
    naomi thinking "That could work."
    # show merchant scowlside
    # merchant "Thanks for the idea."
    # naomi troubled "You're welcome..."
    show merchant frown
    merchant "The president will want to see this before anything moves."
    show merchant thinkingside
    merchant "Let's start on the proposal."
    window hide
    show paperstack:
        xpos 0.4 ypos 0.5 zpos 0 zoom 0.5
        easein 1.0 xpos 0.4 ypos 0.55 zpos 800
    pause
    show time:
        xalign 0.5 yalign 0.5
        ease 1.0 rotate 45
        ease 1.0 rotate -45
        ease 1.0 rotate 0
    pause
    hide time
    show merchant thinking
    merchant "Rides for the children here."
    merchant "Benches for the parents there."
    naomi thinking "And a Ferris wheel?"
    show merchant frownside
    merchant "Too heavy for the roof."
    naomi pain "Aw..."
    show merchant thinkingside
    merchant "..."
    merchant "A small one, perhaps."
    naomi happy "(He's actually considering it.)"
    show merchant resigned
    merchant "..."
    naomi thinking "Yujiro?"
    show merchant frownside
    merchant "I've never been on one."
    naomi surprised "..."
    naomi relieved "Then you'll have to be the first to ride it."
    show merchant surprised
    merchant "..."
    show merchant thinkingside
    merchant "Hm."
    naomi surprised "(Oh, the time.)"
    naomi troubled "(Has it been that long?)"
    show merchant frown
    merchant "We've lost track of time."
    merchant "That's enough for today."
    window hide
    hide paperstack with moveoutbottom
    pause 0.5
    show merchant resigned
    merchant "...Good work."
    image merchant glitched3:
        glitch("merchant resigned")
        pause 0.1
        glitch("merchant resigned",offset=60,randomkey=None)
        pause 0.1
        glitch("merchant resigned")
        pause 0.1
        "merchant resigned"
    show merchant glitched3
    naomi surprised "..."
    naomi relieved "You too."
    $ guy_display = False
    window hide
    hide merchant
    hide office_table
    show bg office:
        xalign 0.8 yalign 0.0 zoom 1.0
    with fade
    naomi relieved "(Planning a store with him was actually... fun.)"
    return

#Fourth visit to office, courage 0-1, choice Y/N
label merchant_6:
    $ encounters["merchant"] += 1
    show merchant frownside:
        xalign 0.65 yalign 0.23 zoom 0.3
    image office_table = "images/merchant/office_table.webp"
    show office_table:
        xalign 0.8 yalign 1.0 zoom 0.5
    naomi sleepy "(Where's Yujiro...?)"
    naomi surprised "(Ah.)"
    naomi thinking "(He looks troubled.)"
    show bg office:
        linear 2.0 xalign 0.8 yalign 0.0 zoom 2.0
    show office_table:
        linear 2.0 xalign 0.8 ypos 2.1 zoom 1.1
    show merchant frownside:
        zoom 0.3
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    naomi troubled "Did something happen?"
    show merchant frown
    merchant "..."
    show merchant scowlfront
    merchant "The old man wants the department store to be accessible by train."
    show merchant resigned
    merchant "We have to rework the proposal."
    show merchant frown
    naomi thinking "Most people come into Asakusa by tram from Ueno."
    naomi thinking "If there was a station right under the store..."
    show merchant surprised
    merchant "..."
    show merchant thinkingside
    merchant "Shoppers would walk straight in from the platform."
    show merchant frown
    merchant "But that means redoing the whole ground floor."
    merchant "And the meeting is tomorrow."
    naomi surprised "Eh?! Tomorrow?"
    naomi troubled "I don't think we can finish all that today."
    show merchant thinkingside
    merchant "It's fine."
    merchant "I'll continue working on it tonight."
    menu:
        naomi troubled "(He's planning to work on it alone?)"
        "Trust him to finish":
            $ write_note("merchant", "Yujiro has to redo the proposal by tomorrow. Left him to it.")
            naomi relieved "Alright, I trust you'll be able to finish it."
            show merchant thinking
            merchant "Of course, I'll get it done."
            $ story_flags["merchant_6_day"] = totaldays
            naomi happy "Good luck tomorrow!"
            show merchant frownside
            merchant "Thanks."  
            hide merchant with dissolve
            hide office_table
            show bg office:
                linear 2.0 xalign 0.8 yalign 0.0 zoom 1.0
            return
        "Insist on helping":
            naomi relieved "I'll stay back to work on it with you."
            merchant "It's alright, I can manage."
            show merchant thinking
            naomi angry "But I'm helping you on this project."
            show merchant surprised
            naomi troubled "I can't let you work on it alone."
            naomi relieved "We'll finish sooner if we work on it together."
            merchant "..."
            $ add_point("merchant")
            $ set_flag("merchant_stayed_late")
            $ write_note("merchant", "Stayed late at the office to redo the proposal with Yujiro. He said he could manage.", True)
            show merchant resigned
            show screen merchant_sign
            merchant "Alright, I got it."
            show merchant happy
            merchant "Let's get started."
            # Gone before the papers, even if the player taps quickly
            hide screen merchant_sign
            window hide
            show paperstack:
                xpos 0.4 ypos 0.5 zpos 0 zoom 0.5
                easein 1.0 xpos 0.4 ypos 0.55 zpos 800
            pause

            # Afternoon: slight dim
            show time:
                xalign 0.5 yalign 0.5
                ease 1.0 rotate 45
                ease 1.0 rotate -45
                ease 1.0 rotate 0
            image merchant discussing:
                "merchant thinking" with Dissolve(0.4)
                pause 1.5
                "merchant thinkingside" with Dissolve(0.4)
                pause 1.5
                "merchant frown" with Dissolve(0.4)
                pause 1.5
                repeat
            show merchant discussing:
                zoom 1.0 matrixcolor BrightnessMatrix(0.0)
                easeout 3.0 matrixcolor BrightnessMatrix(-0.05)
            show bg office:
                matrixcolor BrightnessMatrix(0.0)
                easeout 3.0 matrixcolor BrightnessMatrix(-0.1)
            show office_table:
                matrixcolor BrightnessMatrix(0.0)
                easeout 3.0 matrixcolor BrightnessMatrix(-0.1)
            pause 3.0
            hide time

            # Morning visit: one more stretch of work
            if timeslot == 2:
                naomi thinking "(The afternoon's flying by.)"
                window hide
                show time:
                    xalign 0.5 yalign 0.5
                    ease 1.0 rotate 45
                    ease 1.0 rotate -45
                    ease 1.0 rotate 0
                show merchant discussing:
                    zoom 1.0
                pause 3.0
                hide time

            # Night falls
            show merchant discussing:
                easeout 3.0 matrixcolor BrightnessMatrix(-0.15)
            show bg office:
                easeout 3.0 matrixcolor BrightnessMatrix(-0.3)
            show office_table:
                easeout 3.0 matrixcolor BrightnessMatrix(-0.3)
            naomi thinking "(It's already dark outside...)"
            hide paperstack with moveoutbottom
            show merchant frownside
            merchant "It's late."
            show merchant resigned
            merchant "Let's take a break."

            # show paperstack:
            #     xpos 0.4 ypos 0.5 zpos 0 zoom 0.5
            #     easein 1.0 xpos 0.4 ypos 0.55 zpos 800
            # naomi thinking "..."
            # show time:
            #     xalign 0.5 yalign 0.5
            #     ease 1.0 rotate 45
            #     ease 1.0 rotate -45
            #     ease 1.0 rotate 0
            # image merchant discussing:
            #     "merchant thinking"
            #     pause 0.3
            #     "merchant thinkingside"
            #     pause 0.3
            #     "merchant scowlside"
            #     pause 0.3
            #     "merchant scowlfront"
            #     pause 0.3
            #     "merchant frown"
            #     pause 0.3
            #     "merchant thinking"
            #     pause 0.3
            #     "merchant thinkingside"
            #     pause 0.3
            #     "merchant scowlside"
            #     pause 0.3
            #     "merchant scowlfront"
            #     pause 0.3
            #     "merchant frown"
            # show merchant discussing:
            #     zoom 1.0 matrixcolor BrightnessMatrix(0.0)
            #     easeout 3.0 matrixcolor BrightnessMatrix(-0.1)
            # show bg office:
            #     matrixcolor BrightnessMatrix(0.0)
            #     easeout 3.0 matrixcolor BrightnessMatrix(-0.2)
            # show office_table:
            #     matrixcolor BrightnessMatrix(0.0)
            #     easeout 3.0 matrixcolor BrightnessMatrix(-0.2)
            # naomi thinking "..."
            # pause
            # if timeslot > 0:
            #     show time:
            #         xalign 0.5 yalign 0.5
            #         ease 1.0 rotate 45
            #         ease 1.0 rotate -45
            #         ease 1.0 rotate 0
            #     show merchant discussing
            #     naomi angry "..."
            #     $ timeslot -= 1
            # hide time
            # hide paperstack
            # show merchant frownside
            # merchant "It's late."
            # show merchant resigned
            # merchant "Let's take a break."

            naomi pain "Alright."
            show merchant frownside
            merchant "Wait here, I'll get some coffee."
            hide merchant with moveoutright
            naomi sleepy "(It's getting harder to keep my eyes open...)"
            naomi sleepy "(I'll just rest my eyes for a while...)"
            $ day_display = False
            scene merchant_cutscene_1 with Fade(2.0,0.5,2.0)
            pause
            merchant "You'll catch a cold."
            naomi sleepy "(This scent... Cedarwood...)"
            window hide
            pause

            # Dream
            scene black with Pixellate(2.0, 5)
            show text "{color=#ffffff}A glowing screen. Rows and rows of numbers.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            show text "{color=#ffffff}'Go home. I'll finish the rest.'{/color}":
                xalign 0.7 yalign 0.4
            with dissolve
            pause
            show text "{color=#ffffff}No... I want to stay.{/color}":
                xalign 0.5 yalign 0.8
            with dissolve
            pause
            show text "{color=#ffffff}A quiet laugh, close by.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            show text "{color=#ffffff}A faint whiff of cedarwood.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            hide text with Fade(1.0, 1.0, 1.0)
            $ write_clue("merchant", 2)
            $ day_display = True

            $ totaldays -= 1
            $ dayofweeknumber += 1
            $ timeslot = 2
            $ renpy.pop_call()
            jump office_bldg

# Morning after the proposal meeting
label merchant_7:
    $ encounters["merchant"] += 1
    if not flag("merchant_stayed_late"):
        show merchant frownside:
            xalign 0.65 yalign 0.23 zoom 0.3
        show office_table:
            xalign 0.8 yalign 1.0 zoom 0.5
        naomi troubled "(I wonder how the meeting went.)"
        show bg office:
            linear 2.0 xalign 0.8 yalign 0.0 zoom 2.0
        show office_table:
            linear 2.0 xalign 0.8 ypos 2.1 zoom 1.1
        show merchant frown:
            zoom 0.3
            linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
        $ guy_display = True
        naomi troubled "How did the meeting go?"
        show merchant thinking
        merchant "The proposal was approved."
        naomi happy "That's great!"
        naomi surprised "(He looks exhausted...)"
        naomi troubled "Did you sleep at all?"
        show merchant frownside
        merchant "It was finished on time."
        naomi troubled "That's not what I asked."
        show merchant resigned
        merchant "..."
        show merchant frown
        merchant "I'm fine."
        naomi pain "(He won't admit it.)"
        naomi troubled "Next time, let me help."
        show merchant thinkingside
        merchant "...Hm."
        show merchant thinking
        merchant "Then help with this."
        merchant "The president wants to taste the steak himself."
        merchant "Bring one the next time you come."
        naomi happy "Leave it to me!"
        $ guy_display = False
        window hide
        hide merchant
        hide office_table
        show bg office:
            xalign 0.8 yalign 0.0 zoom 1.0
        with fade
        naomi troubled "(I hope he gets some rest.)"
        return

    else:
        scene bg office:
            xalign 0.8 yalign 0.0
        show staff happy:
            xalign 0.6 zoom 1.5 yalign 0.1
        with Fade(2.0,0.5,2.0)
        staff "Good morning."
        naomi sleepy "Good morning..."
        naomi surprised "I'm still in the office?"
        show staff show:
            ease 1.0 xalign 0.4 zoom 1.5 yalign 0.1
        staff "You fell asleep here last night."
        naomi troubled "I see..."
        naomi thinking "(I smell cedarwood...)"
        naomi surprised "(This coat.)"
        naomi surprised "Yujiro?"
        show staff happy:
            ease 1.0 xalign 0.6 zoom 1.5 yalign 0.1
        staff "The director is in a meeting now."
        naomi relieved "I see."
        naomi relieved "(I'm glad we made it in time.)"
        show staff happy zorder 3.0:
            ease 1.0 xalign 0.6 zoom 2.0 yalign 0.1
        staff "Were you working late last night? He asked us not to wake you."
        naomi blush "Yes... But I must have fallen asleep at some point."
        staff "Ah, it looks like the meeting has ended."
        show merchant frownside:
            xalign 0.65 yalign 0.23 zoom 0.3
        show office_table:
            xalign 0.8 yalign 1.0 zoom 0.5
        show staff happy:
            xalign 0.6 zoom 2.0 yalign 0.1 xzoom -1.0
        staff "I'll go back to my desk."
        hide staff with moveoutright
        merchant "Naomi."
        naomi surprised "!"
        show bg office:
            linear 2.0 xalign 0.8 yalign 0.0 zoom 2.0
        show office_table:
            linear 2.0 xalign 0.8 ypos 2.1 zoom 1.1
        show merchant frown:
            linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
        $ guy_display = True
        merchant "Are you alright? You were really tired."
        naomi blush "I'm sorry I fell asleep!"
        show merchant scowlside
        merchant "I shouldn't have let you work so late."
        naomi blush "You could have woken me up..."
        show merchant thinking
        merchant "You were sleeping so soundly, I-"
        naomi blush "H-here, your coat!"
        show merchant surprised
        merchant "..."
        show merchant resigned
        merchant "Thanks."
        show merchant happy
        merchant "The old man approved the proposal."
        naomi surprised "That's great!"
        show merchant thinkingside
        merchant "He liked the station most of all."
        naomi thinking "The station? That was-"
        show merchant frownside
        merchant "Your idea. I told him."
        naomi blush "..."
        show merchant frownside
        merchant "Naomi, I."
        show merchant scowlside
        merchant "Thanks for staying back with me."
        image merchant glitched:
            glitch("merchant scowlside")
            pause 0.1
            glitch("merchant scowlside",offset=60,randomkey=None)
            pause 0.1
            glitch("merchant scowlside")
            pause 0.1
            glitch("merchant scowlside",offset=60,randomkey=None)
            pause 0.1
            glitch("merchant scowlside")
            "merchant scowlside"
        show merchant glitched
        naomi surprised "..."
        show merchant frown
        naomi relieved "You can rely on me."
        naomi happy "Let's keep working hard together."
        show merchant smile
        merchant "Yeah."
        naomi blush "..."
        show merchant surprised
        merchant "..."
        show merchant frownside
        merchant "You should go home and rest."
        naomi troubled "But there's still work to do after the meeting."
        show merchant frown
        merchant "It can wait."
        merchant "Your rest comes first."
        naomi surprised "(Rest before work? Him?)"
        show merchant thinking
        merchant "One more thing."
        merchant "The president wants to taste the steak himself."
        merchant "Bring one the next time you come."
        naomi surprised "Your father? Tasting my steak?"
        show merchant frownside
        merchant "...Don't burn it."
        naomi happy "Alright. I'll see you soon."
        show merchant frownside
        merchant "Hm."
        naomi troubled "(Is he...)"
        naomi surprised "(Embarrassed??)"
        naomi blush "(It must be my imagination!)"
        $ guy_display = False
        window hide
        hide merchant
        hide office_table
        show bg office:
            xalign 0.8 yalign 0.0 zoom 1.0
        with fade
        naomi blush "(I can still smell the cedarwood...)"
        return

# The president tastes the steak
label merchant_8:
    $ encounters["merchant"] += 1
    $ story_flags["merchant_8_day"] = totaldays
    show merchant thinking:
        xalign 0.65 yalign 0.23 zoom 0.3
    show office_table:
        xalign 0.8 yalign 1.0 zoom 0.5
    naomi happy "Good morning!"
    show merchant frown:
        xalign 0.65 yalign 0.23 zoom 0.3
    merchant "You brought it?"
    show bg office:
        linear 2.0 xalign 0.8 yalign 0.0 zoom 2.0
    show office_table:
        linear 2.0 xalign 0.8 ypos 2.1 zoom 1.1
    show merchant frown:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    $ guy_display = True
    naomi happy "One steak, as ordered."
    show merchant thinking
    merchant "...Still warm."
    show merchant frownside
    merchant "Wait here."
    $ guy_display = False
    hide merchant
    with dissolve
    naomi thinking "(I hope he likes it...)"
    window hide
    show time:
        xalign 0.5 yalign 0.5
        ease 1.0 rotate 45
        ease 1.0 rotate -45
        ease 1.0 rotate 0
    pause 3.0
    hide time
    naomi troubled "(It's been a while.)"

    # He comes back
    show merchant frown:
        xalign 0.5 yalign 0.5 zoom 1.0
    show office_table zorder 2:
        xalign 0.8 ypos 2.1 zoom 1.1
    with dissolve
    $ guy_display = True
    naomi happy "Well? What did he say?"
    merchant "..."
    show merchant thinkingside
    merchant "He finished it."
    naomi surprised "All of it?"
    merchant "...All of it."
    show merchant resigned
    merchant "He said it was very good."
    merchant "...Very good."
    naomi thinking "(He's not looking at me.)"

    menu:
        naomi thinking "(What should I say?)"
        "That's wonderful!":
            $ merchant_offer_asked = False
            $ write_note("merchant", "Took a steak to the president. He finished all of it. Told Yujiro that was wonderful.")
            naomi happy "That's wonderful! Then the café is safe?"
            show merchant surprised
            merchant "..."
            show merchant resigned
            merchant "...I'll come by the café. Soon."
            naomi happy "I'll save you a steak!"
            show merchant frownside
            merchant "..."
            naomi thinking "(He didn't smile.)"
        "Is there something else?":
            $ merchant_offer_asked = True
            $ add_point("merchant")
            $ write_note("merchant", "Took a steak to the president. He finished all of it. Asked Yujiro why he looked like that.", True)
            naomi troubled "Is there something else?"
            show merchant surprised
            show screen merchant_sign
            merchant "..."
            show merchant resigned
            merchant "He made an offer."
            naomi surprised "An offer?"
            show merchant frownside
            merchant "...Not here."
            merchant "It's about your café. You should hear it there."
            merchant "I'll come by. Soon."
            naomi troubled "(What kind of offer...?)"

    # The roof
    show merchant frown
    merchant "One more thing."
    merchant "His architect looked at the roof. It can't hold the rides."
    naomi surprised "Not even the Ferris wheel?"
    show merchant resigned
    merchant "...One thing at a time."

    $ guy_display = False
    window hide
    hide merchant
    hide office_table
    show bg office:
        xalign 0.8 yalign 0.0 zoom 1.0
    with fade
    naomi troubled "(The president liked it. So why...)"
    $ set_flag("merchant_setback_seen")
    return

# Café beat, keep path only: Naomi counts the steak customers
label merchant_cafe_tally:
    naomi thinking "(Another steak... that's twelve today.)"
    customer "I tried the new steak at Fujiya's dining hall in Ginza."
    customer "And?"
    customer "It wasn't this one. So I came back."
    naomi happy "(Thirteen. Fourteen...)"
    naomi troubled "(Some of the regulars haven't come back, though.)"
    naomi angry "(If the president could see these numbers...)"
    $ change_cafe_health(CAFE_COPIED)
    $ set_flag("merchant_tally_seen")
    $ story_flags["merchant_tally_day"] = totaldays
    return

# Café beat after the offer, both paths: Naomi hears about Endo
label merchant_cafe_endo:
    customer "By the way, did you hear? Endo is back in Tokyo."
    customer "Endo? The man who builds the fairground machines?"
    customer "His wooden horses move all by themselves. Light as anything, too."
    naomi surprised "(Rides... light enough for a roof?)"
    customer "I always spot him at the Imperial Hotel's Saturday dance when he's in town."
    naomi thinking "(The roof that can't hold the rides...)"
    naomi angry "(If anyone could build rides for that roof, it's him.)"
    naomi happy "(I have to tell Yujiro!)"
    $ set_flag("merchant_endo_heard")
    return

# Café: the president's offer for the steak recipe (the key choice)
label merchant_9:
    $ story_flags["merchant_9_day"] = totaldays
    show cafetableright zorder 3.0
    $ guy_display = True
    show merchant frownside with dissolve:
        xalign 0.5
    if merchant_offer_asked:
        naomi troubled "(Yujiro. He's come to tell me.)"
    else:
        naomi happy "(Yujiro!)"
    merchant "The steak."
    naomi relieved "...Coming right up."
    window hide
    show steak zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    show merchant resigned
    merchant "..."
    naomi troubled "(He's not eating.)"
    if merchant_offer_asked:
        naomi thinking "The offer. What is it?"
    else:
        naomi thinking "Is something wrong?"
        show merchant frownside
        merchant "The day I came back from the president."
        merchant "I couldn't say it while you were smiling."
        naomi surprised "Say what?"

    # The offer
    show merchant frown
    merchant "The president wants to buy the recipe."
    naomi surprised "Buy it?"
    show merchant frownside
    merchant "Three thousand yen."
    naomi surprised "Three thousand...?!"
    naomi thinking "(That's more than most people earn in years.)"
    show merchant frown
    merchant "Fujiya would serve it in the dining halls. Here and in Ginza."
    naomi troubled "And the café?"
    show merchant resigned
    merchant "...There would be no need for one in the store."
    show merchant frownside
    merchant "And you'd have to take the steak off your menu."
    naomi pain "(So that's the catch.)"
    show merchant frownside
    merchant "And he wants you to stay on the project."
    merchant "As Fujiya's adviser for Asakusa."
    naomi surprised "Me?"
    show merchant thinkingside
    merchant "The station was your idea. He remembers."
    show merchant frown
    merchant "If you sell, the president approves the whole project."
    merchant "If you don't, he'll reconsider whether I should be leading it."

    # Kirako hears it
    show merchant frown:
        zoom 1.0
        linear 0.5 xalign 0.8 zoom 1.0
    show kirako happy with moveinleft:
        xalign 0.2
    kirako "Did I hear three thousand yen?"
    naomi surprised "Kirako!"
    show kirako wink:
        xalign 0.2
    kirako "Dear, that's more than I've saved in ten years."
    naomi troubled "But we wouldn't move into the new store."
    show kirako pout:
        xalign 0.2
    kirako "We never needed a store, dear. We needed to stay open."
    show kirako wink:
        xalign 0.2
    kirako "And you'd still get to work with your director every day."
    naomi blush "He's not MY director!"
    show kirako pout:
        xalign 0.2
    kirako "...But it's your recipe. I won't decide for you."
    hide kirako with moveoutleft
    show merchant frown:
        linear 0.5 xalign 0.5

    naomi troubled "What do you think I should do?"
    show merchant frownside
    merchant "It's a fair price."
    merchant "It's your decision."

    naomi thinking "(If I sell, the café is safe. And I'd still work with Yujiro.)"
    naomi troubled "(...For Fujiya.)"
    naomi thinking "(If I refuse, there's no money. Just a chance, and his father against it.)"
    naomi troubled "(But the deal we had.)"
    naomi pain "(He says it's my decision... but he hasn't said what he wants.)"

    menu:
        naomi thinking "(What should I do?)"
        "Sell the recipe":
            $ set_flag("merchant_sold_recipe")
            $ write_note("merchant", "The president offered 3,000 yen for the steak recipe, and a place on the project. Sold it, so Yujiro's project can go ahead.")
            naomi relieved "It's a good offer. I'll take it."
            naomi relieved "Your project matters too."
            show merchant surprised
            merchant "..."
            show merchant resigned
            merchant "...I'll tell the president."
            naomi troubled "(He doesn't look relieved at all.)"
        "Keep our deal":
            $ add_point("merchant")
            $ write_note("merchant", "The president offered 3,000 yen for the steak recipe. Told Yujiro we made a deal, as partners, and kept it.", True)
            naomi angry "We made a deal."
            naomi troubled "Is selling what you want? Or what your father wants?"
            show merchant surprised
            show screen merchant_sign
            merchant "..."
            show merchant resigned
            merchant "...I gave you my word."
            naomi relieved "Then keep it."
            naomi relieved "And I'll keep mine."
            show merchant frown
            merchant "...I'll tell him."

    if flag("merchant_sold_recipe"):
        show merchant frownside
        merchant "The money will come through the office."
        show merchant frown
        merchant "Come by when you can. There's still the roof."
        $ guy_display = False
        window hide
        # His steak stays on the table until the end of the scene
        hide merchant with dissolve
        naomi troubled "(He didn't touch his steak.)"
        show kirako happy with moveinleft:
            xalign 0.5
        kirako "Wonderful! I'll start on the repairs tomorrow."
        kirako "A new sign, new curtains..."
        kirako "And this is yours, dear. It was your recipe."
        $ money += MERCHANT_RECIPE_SHARE
        naomi surprised "[MERCHANT_RECIPE_SHARE] yen?!"
        show kirako pout
        kirako "..."
        kirako "Then why did you two look so glum?"
        naomi troubled "...Did we?"
        show kirako happy
        kirako "Never mind, dear. It's a good deal."
        hide kirako with dissolve
        naomi troubled "(It is a good deal.)"
        naomi pain "(So why doesn't it feel like one?)"
        naomi troubled "(That was the last steak we'll serve here. It's Fujiya's now.)"
        window hide
        hide steak with dissolve
        # The steak belongs to Fujiya now. Today's menu is left as it is.
        python:
            if "Steak" in unlocked_menu:
                unlocked_menu.remove("Steak")
            all_menu["Steak"] = False
        # merchant_10 (the president's visit) is for the keep path only, so skip it
        $ encounters["merchant"] += 1
        return

    # Keep path
    show merchant frownside
    merchant "He won't take it well. He'll have his cooks copy it."
    naomi smirk "Let them try."
    naomi thinking "Has he ever been here? The president?"
    show merchant surprised
    merchant "The old man? In Asakusa?"

    if get_stage("merchant") >= 2:
        # Comfortable with her: he asks
        $ set_flag("merchant_asked_help")
        show merchant thinking
        merchant "..."
        merchant "He should see it."
        show merchant frownside
        merchant "Naomi."
        naomi surprised "Yes?"
        show merchant resigned
        merchant "I can't show him this on my own."
        show merchant frown
        merchant "Will you help me?"
        naomi surprised "(He asked.)"
        naomi happy "Bring him. I'll save him a seat."
    else:
        # Still guarded: she suggests it
        show merchant frown
        merchant "He has no reason to come."
        naomi happy "Then let's give him one."
        show merchant frownside
        merchant "This is between me and the president."
        naomi thinking "You changed your mind by coming here."
        naomi relieved "Maybe he will too."
        show merchant thinkingside
        merchant "..."
        merchant "...I'll ask him."
        naomi happy "I'll save him a seat."

    # He finally eats
    show merchant thinking
    merchant "..."
    show merchant happy
    merchant "It's good."
    naomi surprised "Eh?"
    merchant "The steak."
    merchant "Keep it on the menu."
    $ guy_display = False
    window hide
    hide merchant
    hide steak
    with dissolve
    show kirako pout with dissolve:
        xalign 0.5
    kirako "No money. And the president against him."
    show kirako wink
    kirako "Dear, I hope he's worth it."
    naomi blush "It's not about him!"
    show kirako happy
    kirako "Of course it isn't."
    hide kirako with dissolve
    naomi angry "(If the president won't take Yujiro's word for it, he can take the café's.)"
    return

# Café: the president visits
label merchant_10:
    show cafetableright zorder 3.0
    $ guy_display = True
    show stranger with dissolve:
        xalign 0.2 ypos 0.05 zoom 0.85
    show merchant frownside with dissolve:
        xalign 0.9
    naomi surprised "(They're here!)"
    merchant "Naomi. This is the president."
    naomi happy "Welcome to Cafe Diamond, sir."
    father "A coffee."
    naomi surprised "(He sounds just like him.)"
    naomi smirk "May I suggest the steak?"
    father "..."
    father "Ginza has done well without a café."
    show merchant frown
    merchant "This isn't Ginza."
    father "So you keep telling me."
    naomi happy "In Asakusa, people come to stay."
    father "Is that so."

    menu:
        naomi thinking "(How do I convince him?)"
        "Show him the tally":
            $ write_note("merchant", "Yujiro brought the president to the cafe. Showed him our numbers. He has people for that.")
            naomi happy "These are our numbers, sir."
            father "I have people for numbers."
            naomi pain "(That didn't work...)"
        "Let him look around":
            $ add_point("merchant")
            $ write_note("merchant", "Yujiro brought the president to the cafe. Let him see it for himself.", True)
            naomi relieved "Take your time, sir."
            naomi thinking "(He should see it for himself.)"
            show merchant surprised
            show screen merchant_sign(1090, 240)
            merchant "..."

    window hide
    show steak zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    customer "Papa, can we come again next week?"
    customer "If you finish your carrots."
    father "..."
    father "That family. They've been here an hour."
    naomi happy "They come every week."
    naomi relieved "It's the only day he's free."
    father "..."

    # Father and son
    father "You never asked to go anywhere like this."
    show merchant frownside
    merchant "You were working."
    father "..."
    father "Hm."
    show merchant resigned
    merchant "...Hm."
    naomi relieved "(I can see the similarity.)"

    # His answer
    father "This wheel on your roof."
    show merchant surprised
    merchant "It's a small one."
    father "Will it hold?"
    show merchant frown
    merchant "I'll make sure of it."
    father "Tell me when it's running."
    show merchant surprised
    merchant "..."
    naomi surprised "And the café, sir?"
    father "My cooks made this steak in Ginza. From the taste alone."
    father "It wasn't this."
    father "..."
    father "People don't climb four floors on an empty stomach."
    father "Three months. If the café doesn't pay for itself by then, it goes."
    naomi happy "(That's a yes. For now.)"
    $ set_flag("merchant_father_approved")
    hide steak
    hide stranger
    with dissolve

    # Yujiro stays behind
    show merchant resigned:
        zoom 1.0
        linear 0.5 xalign 0.5
    merchant "He finished it."
    naomi smirk "So he did."
    show merchant frownside
    if flag("merchant_asked_help"):
        merchant "I'm glad I asked you."
    else:
        merchant "Bringing him here. That was your idea."
        show merchant resigned
        merchant "I should have asked you sooner."
    naomi blush "..."
    show merchant happy
    merchant "Come by the office."
    $ guy_display = False
    window hide
    hide merchant with dissolve
    naomi relieved "(Three months to prove it. We'll make it.)"
    return

# Office, before Naomi has heard about Endo at the café: the roof is next, and
# she'll ask her customers. merchant_11 waits for merchant_cafe_endo
label merchant_office_roof:
    call merchant_roof_greeting
    show merchant frownside
    merchant "I've written to every builder I could find."
    show merchant resigned
    merchant "They all say the rides are too heavy."
    naomi thinking "(There must be someone who can do it.)"
    naomi happy "I'll ask at the café. My customers know everyone."
    show merchant frown
    merchant "...Tell me what you hear."
    $ set_flag("merchant_roof_hint_seen")
    $ guy_display = False
    window hide
    hide merchant
    hide office_table
    show bg office:
        xalign 0.8 yalign 0.0 zoom 1.0
    with fade
    naomi thinking "(I should work a shift, and listen to what the customers say.)"
    return

# The first office visit after merchant_10, or after the recipe is sold.
# Played by merchant_office_roof or merchant_11, whichever comes first
label merchant_roof_greeting:
    show merchant thinking:
        xalign 0.65 yalign 0.23 zoom 0.3
    show office_table:
        xalign 0.8 yalign 1.0 zoom 0.5
    naomi happy "Good morning!"
    if flag("merchant_sold_recipe") and not flag("merchant_roof_hint_seen"):
        show merchant frown:
            xalign 0.65 yalign 0.23 zoom 0.3
        merchant "Miss Naomi. Good morning."
    else:
        show merchant happy:
            xalign 0.65 yalign 0.23 zoom 0.3
        merchant "You came."
    show bg office:
        linear 2.0 xalign 0.8 yalign 0.0 zoom 2.0
    show office_table:
        linear 2.0 xalign 0.8 ypos 2.1 zoom 1.1
    show merchant frown:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    $ guy_display = True
    if flag("merchant_roof_hint_seen"):
        return
    if flag("merchant_sold_recipe"):
        menu:
            naomi troubled "(Miss Naomi...?)"
            "Go along with it":
                $ write_note("merchant", "Yujiro called me Miss Naomi, Fujiya's adviser. Called him Director back.")
                naomi relieved "Good morning, Director."
                show merchant frownside
                merchant "..."
            "Just Naomi will do":
                $ add_point("merchant")
                $ write_note("merchant", "Yujiro called me Miss Naomi, Fujiya's adviser. Told him just Naomi will do.", True)
                naomi smirk "Just Naomi will do."
                show merchant surprised
                show screen merchant_sign
                merchant "..."
                show merchant resigned
                merchant "...Naomi, then."
        show merchant frown
        merchant "The recipe is settled. The roof isn't."
    else:
        merchant "The café is settled. The roof isn't."
    return

# Office: Endo and the dance invite
label merchant_11:
    $ encounters["merchant"] += 1
    call merchant_roof_greeting
    show merchant frownside
    merchant "You look like you have something to tell me."
    naomi happy "About the roof!"
    if not flag("merchant_roof_hint_seen"):
        show merchant frown
        merchant "I said one thing at a time."
        merchant "...This is the next thing."

    # Endo
    naomi thinking "There's a man called Endo. He builds fairground machines."
    naomi happy "They say his wooden horses are light as anything."
    show merchant surprised
    merchant "Endo..."
    show merchant resigned
    merchant "I've written to him three times. He never replies."
    naomi smirk "He goes to the Saturday dance at the Imperial Hotel."
    show merchant surprised
    merchant "How do you know that?"
    naomi happy "I listen to my customers."
    show merchant happy
    merchant "...I should visit your café more often."

    # The invite
    show merchant thinkingside
    if dayofweeknumber == 6:
        merchant "Saturday. That's today."
        show merchant frown
        merchant "Are you free tonight?"
    else:
        merchant "Saturday."
        show merchant frown
        merchant "Are you free this Saturday?"
    naomi surprised "Me?"
    show merchant frownside
    merchant "It's the rule of the dance hall. You have to bring a partner."
    naomi thinking "(Is there really a rule like that?)"
    show merchant thinkingside
    merchant "..."
    naomi blush "(He won't look at me.)"
    naomi relieved "Alright. I'll go with you."
    $ merchant_event = True
    $ mark_calendar("dance", next_date(6))
    show merchant happy
    merchant "Good."
    show merchant frownside
    merchant "I'll pick you up at the café."
    merchant "Wear something you can dance in."
    naomi surprised "Dance? I thought we were going to see Endo."
    show merchant surprised
    merchant "..."
    show merchant frownside
    merchant "We are."
    $ guy_display = False
    window hide
    hide merchant
    hide office_table
    show bg office:
        xalign 0.8 yalign 0.0 zoom 1.0
    with fade
    naomi blush "(It's just work. It's just work.)"
    if "dress_flapper" in wardrobe_dress:
        naomi happy "(I have just the dress for it.)"
    elif dayofweeknumber == 6 and timeslot == 1:
        naomi troubled "(And I have nothing to wear to a dance...)"
    else:
        naomi troubled "(I should look for a dress at the department store.)"
    return

label merchant_dance:

    # Pickup at cafe
    scene bg cafeleft
    show table_left zorder 2.0:
        xalign 1.0 yalign 1.0 zoom 0.5
    with dissolve
    show kirako happy with moveinright
    kirako "Yujiro's here for your date."
    naomi blush "It's not a date!"
    naomi troubled "It's for work."
    show kirako wink
    kirako "Sure, dear."
    if naomi_dress == "dress_flapper":
        show kirako happy
        kirako "I see you're ready to dance all night."
    else:
        show kirako happy
        kirako "Go change into your dancing clothes."
    show kirako wink
    kirako "Have fun!"
    show kirako happy
    hide kirako with moveoutleft
    menu:
        "Change clothes":
            naomi thinking "I'll change clothes quickly."
            window hide
            show screen wardrobe
            naomi happy "I'm ready."
        "Meet Yujiro":
            naomi happy "I'm ready."

    hide table_left
    show bg caferight
    show cafetableright zorder 3.0
    show merchant frownside_suit:
        xalign 0.5 xzoom -1.0
    with pushleft
    $ merchant_name = "Yujiro"
    naomi surprised "(Is that... Yujiro?)"
    naomi blush "(I've only ever seen him in a kimono.)"
    naomi troubled "Did you wait long?"
    show merchant frown_suit:
        xzoom 1.0
    merchant "No, I just-"
    show merchant surprised_suit
    merchant "..."

    if naomi_dress == "dress_flapper":
        naomi blush "..."
        merchant "..."
        naomi troubled "Say something!"
        show merchant frownside_suit
        merchant "You're... not in your apron."
        naomi pain "(That's what he noticed?!)"
        if flag("merchant_asked_steak"):
            naomi smirk "But do you like it?"
            show merchant frown_suit
            merchant "..."
            show merchant resigned_suit
            merchant "...Yes."
            naomi blush "(He answered this time!)"
        else:
            naomi smirk "So? Is it good enough?"
            show merchant resigned_suit
            merchant "...It's more than what I asked for."
            naomi blush "..."
        naomi blush "You look different too."
        show merchant surprised_suit
        merchant "Different."
        naomi relieved "Good different."
        show merchant happy_suit
        merchant "..."
        merchant "Shall we go?"
        naomi happy "Yes."
    else:
        naomi troubled "Is something wrong?"
        show merchant resigned_suit
        merchant "Nothing."
        naomi troubled "(He's so dressed up...)"
        naomi pain "(I'm not dressed for this at all.)"
        show merchant frown_suit
        merchant "Shall we go?"
        naomi relieved "Yes."
    show merchant frownside_suit:
        xzoom -1.0 zoom 1.0

    # At dance hall
    hide merchant
    hide cafetableright
    hide bg caferight
    show bg dancehall 1
    show merchant frownside_suit:
        xalign 0.5
    with fade
    naomi relieved "This place is so grand..."
    show merchant happy_suit
    merchant "Do you like it?"
    naomi happy "It's beautiful."
    show merchant frownside_suit
    merchant "...Good. I wasn't sure you would."
    naomi blush "(He was worried about that?)"
    naomi thinking "(Focus. We're here for work.)"
    naomi thinking "Which one is Mr Endo?"
    show merchant frownside_suit
    merchant "..."
    merchant "I don't know."
    naomi surprised "You don't know what he looks like?"
    show merchant resigned_suit
    merchant "He never replied to my letters."
    show merchant frown_suit
    merchant "I'll ask around. Wait here for me."
    hide merchant with MoveTransition(1.0,leave=offscreenright)
    naomi pain "Phew."
    naomi blush "(Why is my heart beating so quickly?)"

    # Endo finds her first
    show stranger with moveinleft:
        linear 1.0 xalign 0.5
    stranger "Are you alone, miss?"
    naomi surprised "Uh, me?"
    stranger "Would you like to dance?"
    naomi troubled "I'm here with someone."
    stranger "A pity. It's a fine floor. It's on springs, you know."
    naomi surprised "Springs?"
    stranger "It gives under your feet. Strong, but light as anything."
    naomi thinking "(Light as anything...)"
    naomi surprised "You wouldn't be Mr Endo?"
    endo "If I am?"
    naomi happy "Then I need your help. There's a roof in Asakusa."
    naomi troubled "It can't hold a Ferris wheel."
    endo "A department store? Some fellow keeps writing to me about that."
    endo "Very stiff letters."
    naomi smirk "That sounds like him."
    endo "Why does he want a wheel so badly?"
    naomi thinking "..."
    naomi relieved "He's never been on one."
    naomi happy "But he wants everyone else to."
    endo "..."

    # Yujiro storms in
    show stranger:
        linear 0.5 xpos 0.7 ypos 0.05 zoom 0.95
    show merchant scowlfront_suit with moveinleft:
        xalign 0.2 zoom 1.1
    merchant "Oi. Leave her alone."
    naomi smirk "Yujiro. This is Mr Endo."
    show merchant surprised_suit:
        zoom 1.1
    merchant "..."
    endo "So you're the one with the letters."
    show merchant resigned_suit:
        zoom 1.1
    merchant "...My apologies."
    if flag("merchant_sold_recipe"):
        merchant "Miss Naomi is Fujiya's adviser."
        endo "Is she, now."
    endo "Send me the plans for the roof. No more letters."
    endo "She explains it better than you do."
    hide stranger with moveoutright
    $ set_flag("merchant_endo_met")
    show merchant resigned_suit:
        linear 1.0 xalign 0.5
    merchant "...She does."
    naomi blush "..."

    # The rule
    naomi thinking "He came on his own, though."
    show merchant frown_suit:
        zoom 1.1
    merchant "Hm?"
    naomi thinking "You told me it's the rule of the dance hall, to come with a partner."
    show merchant surprised_suit:
        zoom 1.1
    merchant "..."
    show merchant scowlside_suit:
        zoom 1.1
    merchant "I just wanted to bring you with me."
    menu:
        naomi blush "(He wanted to...)"
        "Could have said so":
            # He keeps this promise at the café (merchant_chat_after_dance)
            $ set_flag("merchant_will_say_so")
            $ write_note("merchant", "Told Yujiro he could have just said he wanted me to come. He'll do that next time.")
            naomi relieved "You could have just said so."
            show merchant surprised_suit:
                zoom 1.1
            merchant "..."
            show merchant smile_suit:
                zoom 1.1
            merchant "I'll do that next time."
            naomi blush "(Next time?)"
        "I wanted to come too":
            $ add_point("merchant")
            $ write_note("merchant", "Told Yujiro I wanted to come to the dance hall too. Not for Mr Endo.", True)
            naomi blush "I wanted to come too."
            show merchant surprised_suit:
                zoom 1.1
            merchant "For Endo?"
            naomi blush "No. Not for Endo."
            merchant "..."
            show merchant smile_suit:
                zoom 1.1
            show screen merchant_sign(1090, 120)
            merchant "...Good."

    if naomi_dress == "dress_flapper":
        $ set_flag("merchant_danced")
        play music "<from 7>dance.mp3" fadein 3
        show merchant frownside_suit:
            zoom 1.1
        merchant "Music's starting."        
        show bg dancehall 2:
            matrixcolor BrightnessMatrix(0)
            linear 2.0 zoom 1.2 yalign 0.8 blur 5.0 matrixcolor BrightnessMatrix(-0.1)
        show merchant happy_suit:
            zoom 1.1 yanchor 0.0
            linear 2.0 zoom 2.5 yanchor 0.0 ypos -0.5 matrixcolor BrightnessMatrix(-0.05)
        merchant "Here."
        show bg dancehall 2:
            linear 2.0 zoom 1.3 yalign 0.0 blur 10.0
        show merchant happy_suit:
            linear 2.0 zoom 3.5 yalign 0.15
        naomi blush "...But I don't know how to dance."
        merchant "It's fine. Just follow my lead."
        show bg dancehall 2:
            ease 3.0 xalign 1.0 yalign 0.0
            ease 3.0 xalign 0.5 yalign 0.0
        show merchant happy_suit:
            pause 3.0
            xzoom -1.0
        naomi blush "(He's so close!)"
        window hide
        hide merchant
        show merchant_cutscene_2:
            zoom 1.1 xalign 0.0 yalign 0.8
        with Fade(2.0,0.5,2.0)
        show merchant_cutscene_2:
            ease 4.0 xalign 1.0
        pause
        naomi blush "(He smells like cedarwood...)"
        merchant "I should have said it earlier."
        naomi blush "Said what?"
        merchant "You look beautiful."
        naomi blush "..."
        merchant "Is this... okay?"
        naomi blush "...Yes."
        merchant "Good."
        if get_stage("merchant") >= 2 and not flag("merchant_sold_recipe"):
            merchant "From now on, stay by my side."
            $ persistent.merchant_cutscene_2_unlocked = True
            window hide
            $ day_display = False
            stop music fadeout 2.0

            # Flashback: the real Yujiro asks her the same thing, at the office where they
            # work. His name, who he is to her, and her answer wait for merchant_final_irl
            scene black with Pixellate(2.0, 5)
            show text "{color=#ffffff}The same words. A different room.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            show text "{color=#ffffff}A glowing screen. Two cups of coffee, gone cold.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            show text "{color=#ffffff}City lights, far below. I know this view.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            show text "{color=#ffffff}This is my desk. That one is his.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            show text "{color=#ffffff}'You don't have to answer now.'{/color}":
                xalign 0.7 yalign 0.4
            with dissolve
            pause
            show text "{color=#ffffff}That voice. I hear it every day.{/color}":
                xalign 0.5 yalign 0.8
            with dissolve
            pause
            show text "{color=#ffffff}I turn to him. I can almost see his face.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            show text "{color=#ffffff}I open my mouth to answer.{/color}":
                xalign 0.5 yalign 0.8
            with dissolve
            pause
            play sound "<from 4 to 7>ringing.mp3" fadeout 2
            show text "{color=#ffffff}But all I can hear is ringing.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            hide text with dissolve

            # Back at the dance hall, framed the same as the glitch that follows
            image merchant closeup:
                "merchant happy_suit"
                zoom 3.5 yalign 0.15 xalign 0.5
            $ day_display = True
            show bg dancehall 2:
                zoom 1.3 xalign 0.5 yalign 0.0 blur 10.0 matrixcolor BrightnessMatrix(-0.1)
            show merchant closeup
            with Fade(0.5, 0.0, 1.0)
            # show bg dancehall 2:
            #     zoom 1.3 xalign 0.5 yalign 0.0 blur 10.0 matrixcolor BrightnessMatrix(-0.1)
            #     ease 3.0 xalign 0.0
            # show merchant happy_suit:
            #     zoom 3.5 yalign 0.15 xalign 0.5 xzoom -1.0 matrixcolor BrightnessMatrix(-0.05)
            # with Fade(2.0,0.5,2.0)
            # merchant "Is this... okay?"
            # naomi blush "...Yes."
            # show bg dancehall 2:
            #     ease 3.0 xalign 0.5 yalign 0.0 blur 10.0
            # show merchant smile_suit:
            #     zoom 3.5 yalign 0.15 xzoom 1.0
            # merchant "Good."
            # show merchant happy_suit:
            #     zoom 3.5 yalign 0.15 xzoom 1.0
            # merchant "From now on, stay by my side."
            image merchant glitched2:
                zoom 3.5 yalign 0.15 xalign 0.5
                glitch("merchant happy_suit")
                pause 0.1
                glitch("merchant happy_suit",offset=60,randomkey=None)
                pause 0.1
                glitch("merchant happy_suit")
                pause 0.1
                "merchant happy_suit"
            play sound "<from 4 to 7>ringing.mp3" fadeout 2
            show merchant glitched2
            show bg dancehall 2 as bg_copy at atl_dizzy
            show merchant glitched2
            if persistent.haptics_enabled:
                $ renpy.vibrate(0.5)
            naomi pain "Ngh!" with vpunch
            show bg dancehall 2:
                easeout 0.5 zoom 1.4 xalign 0.5 yalign 0.1 blur 10.0
            show merchant surprised_suit:
                zoom 3.5 yalign 0.15
                easeout 0.5 zoom 4.0 yalign 0.25
            merchant "Naomi!"
            #play music "<from 32>dance.mp3" fadein 1
            merchant "Are you alright?"
            naomi pain "I was dizzy for a moment..."
            naomi troubled "(That desk... It was mine.)"
            show bg dancehall 2:
                easeout 1.0 zoom 1.4 xalign 0.5 yalign 0.0 blur 10.0
            show merchant scowlfront_suit:
                ease 1.0 yalign 0.15
            merchant "I'll take you home."
            naomi troubled "I'm alright-"
            show bg dancehall 2:
                ease 2.0 xalign 0.0 yalign 0.0 blur 10.0
            show merchant scowlside_suit:
                zoom 4.0 yalign 0.15 xzoom -1.0
            merchant "We're leaving now."
            stop music fadeout 3
            hide merchant
            $ merchant_dream = True
            $ set_flag("merchant_will_ask")
        else:
            hide merchant_cutscene_2
            $ persistent.merchant_cutscene_2_unlocked = True
            show bg dancehall 2:
                ease 3.0 xalign 1.0 yalign 0.0
                ease 3.0 xalign 0.5 yalign 0.0
            # As close as he was before the picture
            show merchant happy_suit:
                zoom 3.5 xalign 0.5 yalign 0.15 matrixcolor BrightnessMatrix(-0.05)
                pause 3.0
                xzoom -1.0
            naomi blush "(If only this moment could last forever!)"
            merchant "You're getting the hang of it."
            naomi blush "..."
            stop music fadeout 3
            merchant "Come on, I'll take you home."

    else:
        show merchant scowlside_suit
        merchant "Anyway. We got what we came for."
        show merchant frown_suit:
            zoom 1.0 xzoom -1.0
        naomi thinking "(The music's starting.)"
        merchant "..."
        naomi troubled "(He's looking at the dance floor.)"
        merchant "...Let's go."
        hide merchant
    
    # Outside the café
    if naomi_dress == "dress_flapper":
        hide merchant
        hide bg_copy
        hide bg dancehall
        show bg cafeleft:
            matrixcolor BrightnessMatrix(-0.2)
        show merchant frownside_suit:
            xalign 0.5        
        show table_left:
            xalign 1.0 yalign 1.0 zoom 0.5
        with fade
        if get_stage("merchant") >= 2 and not flag("merchant_sold_recipe"):
            naomi troubled "(He hasn't said a word since we left.)"
            naomi blush "(He hasn't let go of my hand, either.)"
            naomi relieved "I'm alright now. Really."
            show merchant frown_suit
            merchant "You went pale."
            show merchant resigned_suit
            merchant "For a moment, you didn't answer me."
            naomi surprised "..."
            merchant "Don't do that again."
            naomi smirk "Is that an order, Director?"
            show merchant frownside_suit
            merchant "...A request."
            naomi blush "..."
            show merchant frown_suit
            merchant "What I said in there."
            naomi blush "(Stay by my side...)"
            show merchant resigned_suit
            merchant "You don't have to answer tonight."
            show merchant smile_suit
            merchant "I'll ask again."
            hide merchant with dissolve
            naomi blush "(My hand feels cold now.)"
        else:
            naomi pain "I'm sorry I stepped on your foot."
            show merchant frown_suit
            merchant "Twice."
            naomi surprised "You counted?!"
            show merchant happy_suit
            merchant "You're not the only one who keeps a tally."
            naomi blush "..."
            show merchant surprised_suit
            merchant "Naomi, I..."
            naomi surprised "Yes?"
            merchant "..."
            show merchant resigned_suit
            merchant "...Good night."
            hide merchant with dissolve
            naomi troubled "(What was he going to say?)"
        hide bg caferight

    # Back home
    hide bg dancehall
    show bg bedroom
    with fade
    show cat neutral with moveinbottom
    if naomi_dress == "dress_flapper":
        if flag("merchant_will_ask"):
            cat "Meow."
            naomi troubled "I know, I'm back early. I had a dizzy spell."
            show cat eyeroll
            cat "Meow."
            naomi relieved "I'm fine! He just worries too much."
            show cat happy
            cat "Meow."
            naomi blush "...I didn't say I minded."
            # The flashback during the dance
            naomi troubled "But something strange happened."
            show cat neutral
            cat "..."
            naomi thinking "I saw an office, high above the city. I worked there."
            naomi thinking "Someone sat at the desk next to mine."
            naomi blush "He asked me the same thing Yujiro did."
            show cat happy
            cat "Meow."
            naomi troubled "No. I almost saw his face."
            show cat neutral
            cat "..."
            naomi troubled "It didn't feel like a dream. It felt like remembering."
            naomi pain "And I never answered him."
            $ write_clue("merchant", 3)
            show cat eyeroll
            cat "Meow."
            naomi blush "...Which one? Either of them."
        else:
            cat "Meow."
            naomi happy "What? I'm not smiling."
            show cat eyeroll
            cat "Meow."
            naomi blush "...Maybe a little."
        hide cat with moveoutbottom
        naomi blush "(My heart is still racing...)"
    else:
        cat "Meow."
        naomi troubled "He said we got what we came for."
        show cat huff
        cat "Meow."
        naomi pain "I know. I should have worn something else."
        hide cat with moveoutbottom
        naomi thinking "(Would it have been different?)"
    $ merchant_ending = True
    $ merchant_event = False
    call screen bedroom

# Office, after the dance: the model wheel, then the ending
# The start of Yujiro's endings, on her last evening (like musician_last_evening)
label merchant_last_evening:
    if flag("merchant_delivery_told"):
        naomi blush "(Yujiro wants me to be there when it arrives.)"
    else:
        naomi blush "(I want to see Yujiro before I go.)"
    naomi thinking "(My train isn't for a few hours.)"
    stop music fadeout 3.0
    $ visit_place("office")
    scene bg office:
        xalign 0.8 yalign 0.0
    with Fade(2.0,0.5,0.5)
    naomi thinking "(Everyone's hard at work.)"
    naomi surprised "(...Except him.)"
    jump merchant_12

label merchant_12:
    show merchant thinking:
        xalign 0.65 yalign 0.23 zoom 0.3
    show office_table:
        xalign 0.8 yalign 1.0 zoom 0.5
    image model_wheel = "images/merchant/ferris_wheel.webp"
    show model_wheel zorder 3.0 with dissolve:
        xanchor 0.5 yanchor 0.5 xpos 0.25 ypos 0.65
    naomi happy "I'm here!"
    show merchant surprised:
        xalign 0.65 yalign 0.23 zoom 0.3
    merchant "Naomi. Come here. Quickly."
    naomi surprised "(Is he... excited?)"
    show bg office:
        linear 2.0 xalign 0.8 yalign 0.0 zoom 2.0
    show office_table:
        linear 2.0 xalign 0.8 ypos 2.1 zoom 1.1
    show merchant happy:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    $ guy_display = True
    window hide
    pause
    naomi surprised "Is that...?"
    merchant "Endo sent it this morning."
    merchant "It's built to scale. The roof can hold it."
    naomi happy "You did it!"
    show merchant frownside
    merchant "We did."
    naomi blush "..."

    # The first ride
    naomi thinking "Does it turn?"
    show merchant thinkingside
    merchant "I haven't tried it."
    naomi surprised "Why not?"
    show merchant frown
    merchant "You said I should be the first to ride it."
    show merchant resigned
    merchant "I didn't want to be the first alone."
    naomi blush "..."
    show merchant frownside
    merchant "Here. The handle."
    naomi relieved "Together?"
    show merchant smile
    merchant "Together."
    window hide
    show model_wheel:
        rotate 0
        linear 8.0 rotate 360
        repeat
    pause 2.0
    naomi happy "It's moving!"
    merchant "..."
    naomi relieved "(I've never seen him smile like that.)"

    # His father and the café
    show merchant happy
    merchant "I'll tell the old man it's running."
    naomi smirk "He'll want a turn."
    show merchant resigned
    merchant "He'll say he's inspecting it."
    if flag("merchant_sold_recipe"):
        show merchant frownside
        merchant "The dining hall on the fourth floor will serve your steak."
        naomi relieved "...That's good."
        naomi troubled "(The café is safe. Kirako's painting a new sign.)"
        naomi pain "(So why does the fourth floor feel empty?)"
    else:
        show merchant frown
        merchant "The café is in the plans, too. Fourth floor."
        merchant "Under its own name. Your owner was very clear."
        naomi happy "(Three months to prove it. We'll make it.)"

    # Something doesn't fit
    naomi relieved "(Watching it turn, I can still see my mother. Too scared to look down.)"
    naomi thinking "(We were so high up. Higher than any building here...)"
    naomi troubled "(...Where was that?)"
    show merchant surprised
    merchant "Naomi?"
    naomi troubled "It's nothing."
    hide model_wheel with dissolve
    $ guy_display = False

    # She's spending the evening with Hideo: only a goodbye
    if story_flags.get("last_evening") == "musician":
        jump merchant_goodbye

    # Real-world ending: kept the deal (key choice) and 6 points or more
    if not flag("merchant_sold_recipe") and get_stage("merchant") >= 4:
        show merchant frownside
        merchant "..."
        show merchant frown
        if flag("merchant_will_ask"):
            merchant "I said I'd ask again."
        else:
            merchant "There's something I want to ask you."
        naomi blush "..."
        jump merchant_final_irl
    # Relationship ending: 6 points or more, but she sold the recipe
    elif get_stage("merchant") >= 4:
        show merchant frown
        merchant "There's one more thing."
        jump merchant_final_not
    # Ordinary ending: under 6 points, on both paths
    else:
        jump merchant_ending_ordinary

# The afternoon of her last day, if she's spending the evening with Hideo.
# Called through merchant_12 from last_day_goodbyes, so it returns there
label merchant_goodbye:
    show merchant frownside
    if get_stage("merchant") >= 4:
        merchant "You have somewhere to be."
        naomi surprised "How did you know?"
        show merchant thinkingside
        merchant "You've looked at the clock four times."
        naomi troubled "You counted?"
        show merchant resigned
        merchant "...Go. You'll be late."
    else:
        show merchant thinkingside
        merchant "There's an empty desk here."
        naomi smirk "Is that an offer, Director?"
        show merchant frownside
        merchant "It's an observation."
    show merchant resigned
    merchant "...Good work, Naomi."
    naomi relieved "You too."
    naomi pain "(Why does that make me want to cry?)"
    return

label merchant_final_irl:
    show merchant resigned
    merchant "Do you remember the first time I came to your café?"
    naomi smirk "You said our coffee tasted the same as everyone else's."
    show merchant frownside
    merchant "You said there was nothing to stay for in my store."
    naomi troubled "I meant the store."
    show merchant resigned
    merchant "It was true of me, too."
    naomi surprised "..."
    show merchant frown
    merchant "I told everyone to leave it to me."
    merchant "It was easier than letting them see me fail."
    naomi relieved "You told me that, too."
    show merchant happy
    merchant "You stayed anyway."
    naomi blush "..."
    show merchant frownside
    merchant "I'm still harsh. I still work too much."
    show merchant smile
    merchant "But I don't want to do it alone anymore."
    naomi happy "And you don't have to."

    # Naomi's turn
    show merchant frown
    merchant "What about you?"
    naomi surprised "Me?"
    merchant "The café. Your customers. Me. You look after everyone."
    merchant "What do you want, Naomi?"
    naomi surprised "(What do I want...?)"
    naomi troubled "(No one's ever asked me that.)"
    show merchant smile
    merchant "Will you stay by my side?"
    naomi blush "I..."
    image merchant glitched4:
        glitch("merchant smile")
        pause 0.1
        glitch("merchant smile",offset=60,randomkey=None)
        pause 0.1
        glitch("merchant smile")
        pause 0.1
        "merchant smile"
    show merchant glitched4
    naomi sleepy "(This scent...)"

    # Waking sequence
    $ day_display = False
    show black1:
        xalign 0.5 yalign 1.0 #full close
    show black2:
        xalign 0.5 yalign 0.0 #full close
    window hide
    with Pixellate(2.0,5)
    show text "{color=#ffffff}Cedarwood...{/color}":
        xalign 0.5 yalign 0.8
    pause
    hide merchant
    hide bg
    show text "{color=#ffffff}A wheel, turning high above the city.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}My mother's hand in mine. Too scared to look down.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}That was home.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}A glowing screen. Rows and rows of numbers.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'...Good work.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}My senior at work. He never said more than he had to.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'Go home. I'll finish the rest.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}No. I want to stay.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'Thanks for staying back with me.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}'From now on, stay by my side.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}I never got to answer.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}What was his name?{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'Just Yujiro will do.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    hide text with dissolve

    # Hospital scene
    show bg irl
    show black1 zorder 2:
        xalign 0.5 yalign 1.0 #full close
        easein 3.5 yalign 1.3 #part open
        pause 0.5
        easeout 2.5 yalign 3.5 #full open
    show black2 zorder 2:
        xalign 0.5 yalign 0.0 #full close
        easein 3.5 yalign -0.3 #part open
        pause 0.5
        easeout 2.5 yalign -2.5 #full open
    show merchant frownside zorder 1:
        zoom 2.5 yalign 0.0 xalign 0.1
    show text "{color=#ffffff}Yujiro...{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    pause
    hide black1
    hide black2
    hide text
    show merchant surprised:
        zoom 2.5 yalign 0.0 xalign 0.1
        easein 0.5 zoom 3.0 yalign 0.05 xpos -0.15
    show text "{color=#ffffff}'Naomi!'{/color}" zorder 3:
        xalign 0.6 yalign 0.8 alpha 1.0
    pause
    show merchant surprised:
        zoom 3.0 yalign 0.05 xpos -0.15
    show text "{color=#ffffff}'You're awake.'{/color}" zorder 3:
        xalign 0.6 yalign 0.8
    pause
    show text "{color=#ffffff}Where...am I?{/color}" zorder 3:
        xalign 0.8 yalign 0.8
    pause
    show merchant resigned:
        zoom 3.0 yalign 0.05 xpos -0.15
    show text "{color=#ffffff}'The hospital.'{/color}" zorder 3:
        xalign 0.6 yalign 0.8
    pause
    show merchant frown:
        zoom 3.0 yalign 0.05 xpos -0.15
    show text "{color=#ffffff}'You've been out for two days.'{/color}" zorder 3:
        xalign 0.75 yalign 0.8
    pause
    show text "{color=#ffffff}Two days...?{/color}" zorder 3:
        xalign 0.8 yalign 0.8
    pause
    show text "{color=#ffffff}What about...work?{/color}" zorder 3:
        xalign 0.8 yalign 0.8
    pause
    show merchant scowlfront:
        zoom 3.0 yalign 0.05 xpos -0.15
    show text "{color=#ffffff}'Work? With you here?'{/color}" zorder 3:
        xalign 0.7 yalign 0.8
    pause
    show text "{color=#ffffff}The cat...?{/color}" zorder 3:
        xalign 0.8 yalign 0.8
    pause
    show text "{color=#ffffff}'Safe. The vet brought you in.'{/color}" zorder 3:
        xalign 0.7 yalign 0.8
    pause
    # Kirako's (kirako_cake). Nobody says who left it
    show text "{color=#ffffff}There's a plate by the bed, with a cloth over it.{/color}" zorder 3:
        xalign 0.8 yalign 0.8
    pause
    show merchant resigned:
        zoom 3.0 yalign 0.05 xpos -0.15
    show text "{color=#ffffff}'Always worrying about others.'{/color}" zorder 3:
        xalign 0.8 yalign 0.8
    pause
    show text "{color=#ffffff}Then...this one's for me.{/color}" zorder 3:
        xalign 0.8 yalign 0.8
    pause
    show text "{color=#ffffff}Yes.{/color}" zorder 3:
        xalign 0.8 yalign 0.8
    pause
    show merchant frown:
        zoom 3.0 yalign 0.05 xpos -0.15
    show text "{color=#ffffff}'...Yes?'{/color}" zorder 3:
        xalign 0.6 yalign 0.8
    pause
    show text "{color=#ffffff}I'll stay by your side.{/color}" zorder 3:
        xalign 0.8 yalign 0.8
    pause
    hide text
    show merchant surprised:
        zoom 3.0 yalign 0.05 xpos -0.15
    pause
    show merchant smile:
        zoom 3.0 yalign 0.05 xpos -0.15
    show text "{color=#ffffff}'Rest. I'll call for the doctor.'{/color}" zorder 3:
        xalign 0.75 yalign 0.8
    pause
    scene black with Dissolve(2.0)

    # Final cutscene
    stop music fadeout 3
    show text "{color=#ffffff}A glowing screen. Rows and rows of numbers.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}Go home, Yujiro. I'll finish the rest.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'No.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}'I want to stay.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause

    # The wheel
    show text "{color=#ffffff}That Sunday, I took him on his first Ferris wheel.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}He didn't look down once.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    play music "<from 7>dance.mp3" fadein 3
    hide black1
    hide black2
    hide merchant
    hide text
    # Picture 1: the look
    show merchant_cutscene_3a:
        xalign 0.0 yalign 0.4 zoom 1.8
        pause 3.0
        ease 6.0 zoom 1.0
    with Fade(2.0,0.5,0.5)
    pause
    show expression Text("He was looking at me.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.5 yalign 0.93
    with dissolve
    pause
    hide text with dissolve
    # Picture 2: the almost-kiss
    show merchant_cutscene_3b zorder 1:
        xalign 0.55 yalign 0.35 zoom 1.0
        pause 2.0
        ease 10.0 zoom 1.2
    with Dissolve(2.0)
    pause
    show expression Text("'Is this... okay?'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.7 yalign 0.93
    with dissolve
    pause
    show expression Text("Yes.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.3 yalign 0.93
    with dissolve
    pause
    show expression Text("Took you long enough.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.3 yalign 0.93
    with dissolve
    pause
    show black1 zorder 2:
        xalign 0.5 yalign 1.0 #full close
    show black2 zorder 2:
        xalign 0.5 yalign 0.0 #full close
    show text "{color=#ffffff}And this time, I was awake.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with Fade(2.0,0.5,0.5)
    pause
    hide text
    call notebook_ending("merchant", awake=True)
    show text "{color=#ffffff}Thank you for playing!{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with Fade(2.0,0.5,0.5)
    pause
    $ renpy.full_restart()

# Fewer than 6 points: he can't say it, and neither can she.
# Everything from "Back at the café" can move into the last evening with Kirako
# once that is written (see claude/route-endings.md)
label merchant_ending_ordinary:
    show merchant frownside
    merchant "..."
    if flag("merchant_will_ask"):
        # He asked her at the dance, and said he'd ask again
        show merchant frown
        merchant "I said I'd ask again."
        naomi blush "(Stay by my side...)"
        show merchant thinkingside
        merchant "..."
        naomi troubled "(He's looking at the wheel, not at me.)"
    show merchant thinkingside
    merchant "There's an empty desk here."
    naomi surprised "(It's right next to his.)"
    naomi smirk "Is that an offer, Director?"
    show merchant frownside
    merchant "It's an observation."
    naomi relieved "It's a nice desk."
    show merchant frown
    merchant "...It gets the morning light."
    window hide
    pause
    naomi thinking "(He's waiting for me to say something.)"
    naomi troubled "(And I'm waiting for him.)"
    show merchant frownside
    merchant "Your owner will be wondering where you are."
    naomi relieved "...She will."
    show merchant resigned
    merchant "...Good work, Naomi."
    naomi relieved "You too."
    naomi pain "(Why does that make me want to cry?)"

    # Back at the café
    stop music fadeout 3.0
    hide office_table
    scene bg caferight_empty
    show cafetableright zorder 3.0
    show kirako happy:
        xalign 0.5
    with Fade(2.0,0.5,0.5)
    kirako "Well? Did it turn?"
    naomi happy "All the way round."
    show kirako pout
    kirako "And the director? What did he say?"
    naomi relieved "He said 'good work'."
    kirako "Is that all?"
    naomi troubled "It's a lot, from him."
    kirako "..."
    show kirako happy
    if flag("merchant_sold_recipe"):
        kirako "Well, I've a new sign to put up, and nobody to hold the ladder."
        naomi smirk "Make the director hold it."
    else:
        kirako "Well, we've three months to impress that president."
        # Kirako's own words at breakfast
        naomi relieved "You've kept this place open on less."
    show kirako wink
    kirako "I'll cut you some cake for the train."
    call going_home("merchant")

# 6 points or more, but she sold the recipe: together, and she never wakes up
label merchant_final_not:
    show merchant frownside
    if flag("merchant_sold_recipe"):
        merchant "Your contract. As Fujiya's adviser."
    else:
        merchant "The contract. For the café."
    window hide
    show paperstack zorder 4.0:
        xpos 0.4 ypos 0.5 zpos 0 zoom 0.5
        easein 1.0 xpos 0.4 ypos 0.55 zpos 800
    pause
    if flag("merchant_sold_recipe"):
        naomi surprised "...My contract?"
        show merchant frown
        merchant "Read it."
        naomi thinking "Adviser, Asakusa store. Fujiya Department Store..."
    else:
        naomi happy "I'll take it to Kirako!"
        show merchant frown
        merchant "Read it first."
        naomi thinking "Fourth floor. Name, Cafe Diamond..."
    naomi thinking "Term..."
    naomi surprised "'For as long as Naomi stays'?"
    show merchant frownside
    merchant "..."
    naomi smirk "Is that a normal term?"
    show merchant thinkingside
    merchant "No."
    naomi blush "..."
    show merchant resigned
    merchant "I didn't know how to put it in words."
    naomi relieved "So you put it in a contract."
    show merchant frown
    merchant "Will you?"
    naomi blush "Will I what?"
    show merchant frownside
    merchant "Stay."
    naomi blush "..."
    naomi troubled "My train's tonight."
    show merchant frown
    merchant "I know. I checked the timetable."
    show merchant resigned
    merchant "If you want to go, I'll take you to the station."
    # She decides to stay. The door and the street are from last_day_breakfast
    naomi thinking "(Home. The door. The street.)"
    naomi troubled "(I still can't picture any of it.)"
    naomi relieved "(But I can picture a desk, next to his.)"
    window hide
    pause
    naomi happy "Where do I sign?"
    show merchant surprised
    merchant "Your train..."
    naomi smirk "I hope it leaves on time."
    show merchant smile
    merchant "..."
    naomi happy "I've already said goodbye to everyone, you know."
    show merchant thinkingside
    merchant "Tell them the plans have changed."
    hide paperstack with dissolve
    show merchant happy
    merchant "I'll get the seal."
    hide merchant with moveoutright

    naomi blush "(A contract. That's so like him.)"
    if flag("merchant_sold_recipe"):
        naomi happy "(The café is safe. And I have Yujiro.)"
    else:
        naomi happy "(Cafe Diamond is saved. And I have Yujiro.)"
    naomi happy "I'm so happy, I feel like I'm dreaming!"
    naomi thinking "..."
    naomi thinking "(That wheel... Where have I seen one before?)"
    naomi troubled "What if it's all just a dream?"
    $ day_display = False
    window hide
    scene black with Fade(2.0,0.5,0.5)
    call notebook_ending("merchant")
    show text "{color=#ffffff}Sweet dreams.{/color}":
        xalign 0.5 yalign 0.5
    with Fade(2.0,0.5,0.5)
    pause
    $ renpy.full_restart()
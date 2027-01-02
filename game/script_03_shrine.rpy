# The six charms on the counter. Each one turns into its "sold out" sign by itself
# when there are none left, so the two always sit in the same spot and zoom together.
image counter_strength = ConditionSwitch("o_strength > 0", "omamori_strength", "True", Transform("images/dept/soldout.webp", zoom=0.13))
image counter_money = ConditionSwitch("o_money > 0", "omamori_money", "True", Transform("images/dept/soldout.webp", zoom=0.13))
image counter_love = ConditionSwitch("o_love > 0", "omamori_love", "True", Transform("images/dept/soldout.webp", zoom=0.13))
image counter_charisma = ConditionSwitch("o_charisma > 0", "omamori_charisma", "True", Transform("images/dept/soldout.webp", zoom=0.13))
image counter_intelligence = ConditionSwitch("o_intelligence > 0", "omamori_intelligence", "True", Transform("images/dept/soldout.webp", zoom=0.13))
image counter_job = ConditionSwitch("o_job > 0", "omamori_job", "True", Transform("images/dept/soldout.webp", zoom=0.13))

## How a visit goes:
##   shrine       -> the wide view, the welcome, then zooms in
##   shrine_ask   -> the miko's question: charms, fortune or Leave
##   shrine_back  -> "That's all" at the charms, returns to her question
##   shrine_leave -> zooms out, and the visit is over

label shrine:
    $ counter_window_restore()
    $ visit_place("shrine")
    scene bg shrine:
        zoom 0.5 xalign 1.0 yalign 1.0 
    show miko happy:
        xalign 0.75 yalign 0.5 zoom 0.35
    show shrine_counter:
        xalign 1.0 yalign 1.0 zoom 0.5
    show counter_strength:
        xpos 0.65 ypos 0.59 zoom 1.0
    show counter_money:
        xpos 0.7 ypos 0.59 zoom 1.0
    show counter_love:
        xpos 0.75 ypos 0.59 zoom 1.0
    show counter_charisma:
        xpos 0.8 ypos 0.59 zoom 1.0
    show counter_intelligence:
        xpos 0.85 ypos 0.59 zoom 1.0
    show counter_job:
        xpos 0.9 ypos 0.59 zoom 1.0
    show omikuji_0:
        xalign 0.5 yalign 0.6 zoom 0.5
    pause
    miko "Welcome to Asakusa Shrine."
    call shrine_zoom_in
    if encounters["fighter"] > 0:
        jump shrine_ask
    # Until her first fortune, that is all the miko offers
    miko "Would you like to draw your fortune for 2 yen?"
    menu:
        "Yes (2 yen)" if money >=2:
            $ encounters["fighter"] += 1
            naomi happy "I'll give it a go."
            call shrine_fortune
            if omikuji == "omikuji_daikichi":
                call fighter_1_daikichi
            else:
                call fighter_1_kyo
            call shrine_zoom_in
            jump shrine_ask
        "No":
            naomi relieved "Not this time, thank you!"
            jump shrine_leave

label shrine_ask:
    # On its own first, so the choices don't cover her while the view zooms in
    miko "How can I help you?"
    menu:
        "Buy a charm":
            jump shrine_charms
        "Draw fortune (2 yen)" if money >=2:
            jump shrine_draw_again
        "Leave":
            jump shrine_leave

label shrine_ask_again:
    menu:
        miko "Is there anything else?"
        "Buy a charm":
            jump shrine_charms
        "Draw fortune (2 yen)" if money >=2:
            jump shrine_draw_again
        "Leave":
            jump shrine_leave

label shrine_charms:
    naomi happy "I would like to buy a charm."
    # No dialogue box at the counter: it would cover the charms
    $ counter_window_off()
    window hide
    call screen asakusa_shrine

label shrine_back:
    $ counter_window_restore()
    # She moved aside for the charms, so she comes back to the middle
    show miko happy:
        xalign 0.9
        easein 1.5 xalign 0.63
    jump shrine_ask_again

label shrine_draw_again:
    naomi happy "I would like to draw my fortune."
    call shrine_fortune
    if omikuji == "omikuji_daikichi" and "omikuji_daikichi" not in inventory:
        $ inventory.update({"omikuji_daikichi":["A slip of paper predicting good fortune."]})
    # The fortune box goes back on the counter
    show omikuji_0:
        rotate None xalign 0.11 yalign 0.66 zoom 0.8
    jump shrine_ask_again

label shrine_leave:
    call shrine_zoom_out
    # Goes on by itself once the view has zoomed out
    miko "See you again!{nw=3.0}"
    # Deduct timeslot and check if morning or afternoon
    call end_activity()

label shrine_fortune:
    $ money -= 2
    show omikuji_0:
        xalign 0.5 yalign 0.5 zoom 1.5
    miko "Here, go ahead and shake it."
    # A hand taps on the box, only the first time she draws one
    show screen tap_hint(980, 600, "omikuji")
    pause
    show omikuji_0:
        rotate 45
    pause
    show omikuji_0:
        rotate -45
    pause
    hide omikuji_0
    show omikuji_1:
        xalign 0.5 yalign 0.5 zoom 1.5 rotate 40
    pause
    hide screen tap_hint
    $ mark_explored("omikuji")
    hide omikuji_1
    $ omikuji = renpy.random.choice(("omikuji_daikichi","omikuji_kyo"))
    if omikuji == "omikuji_daikichi":
        show omikuji_daikichi
        naomi happy "I got a good fortune!"
        hide omikuji_daikichi
        show miko happy
        miko "Be sure to keep your good fortune close to you."
    if omikuji == "omikuji_kyo":
        show omikuji_kyo
        naomi troubled "I got a bad one..."
        hide omikuji_kyo
        show miko happy
        miko "Tie your fortune to the tree before you leave."
    return

label shrine_zoom_in:
    show bg shrine:
        linear 3.0 xalign 1.0 yalign 0.5 zoom 0.65
    show miko:
        linear 3.0 xalign 0.63 yalign 0.6 zoom 0.6
    show shrine_counter:
        anchor (1.0,1.0)
        linear 3.0 xalign 1.0 ypos 1.28 zoom 0.8
    show counter_strength:
        linear 3.0 xpos 0.44 ypos 0.61 zoom 1.8
    show counter_money:
        linear 3.0 xpos 0.53 ypos 0.61 zoom 1.8
    show counter_love:
        linear 3.0 xpos 0.61 ypos 0.61 zoom 1.8
    show counter_charisma:
        linear 3.0 xpos 0.7 ypos 0.61 zoom 1.8
    show counter_intelligence:
        linear 3.0 xpos 0.78 ypos 0.61 zoom 1.8
    show counter_job:
        linear 3.0 xpos 0.86 ypos 0.61 zoom 1.8
    show omikuji_0:
        linear 3.0 xalign 0.11 yalign 0.66 zoom 0.8
    return

label shrine_zoom_out:
    show bg shrine:
        linear 3.0 zoom 0.5 xalign 1.0 yalign 1.0 
    show miko happy:
        linear 3.0 xalign 0.75 yalign 0.5 zoom 0.35
    show shrine_counter:
        linear 3.0 xalign 1.0 yalign 1.0 zoom 0.5
    show counter_strength:
        linear 3.0 xpos 0.65 ypos 0.59 zoom 1.0
    show counter_money:
        linear 3.0 xpos 0.7 ypos 0.59 zoom 1.0
    show counter_love:
        linear 3.0 xpos 0.75 ypos 0.59 zoom 1.0
    show counter_charisma:
        linear 3.0 xpos 0.8 ypos 0.59 zoom 1.0
    show counter_intelligence:
        linear 3.0 xpos 0.85 ypos 0.59 zoom 1.0
    show counter_job:
        linear 3.0 xpos 0.9 ypos 0.59 zoom 1.0
    show omikuji_0:
        rotate None xalign 0.11 yalign 0.66 zoom 0.8
        linear 3.0 xalign 0.5 yalign 0.6 zoom 0.5
    return

label fighter_1_daikichi:
    $ fighter_name = "???"
    window hide
    call shrine_zoom_out
    show fighter bummed:
        xpos -0.7 yalign 0.5 zoom 1.75
        linear 3.0 xalign 0.4 yalign 0.5 zoom 1.0
    pause
    fighter "Ah, crap! I got a bad one."
    menu:
        "Offer yours":
            naomi relieved "Here, you can have mine instead."
            window hide
            show omikuji_daikichi:
                zoom 0.5 xalign 0.8 yalign 0.8
            pause
            show fighter surprised
            fighter "Eh? Are you serious?"
            show fighter blush
            fighter "A pretty girl is offering me her good fortune?"
            naomi blush "..."
            show fighter happy
            fighter "Thank you for the kind offer. But I can't possibly take your good fortune."
            show fighter grin
            fighter "I'll be fine, don't worry about me!"
            naomi thinking "How about this?"
            window hide
            hide omikuji_daikichi
            show fighter surprised
            show omikuji_daikichi_tear:
                zoom 0.5 xalign 0.8 yalign 0.8
            pause
            hide omikuji_daikichi_tear
            show omikuji_daikichi_half:
                xalign 0.75 yalign 0.8 zoom 0.5
            show omikuji_daikichi_half2:
                xalign 0.85 yalign 0.8 zoom 0.5
            naomi happy "Here, we can share it."
            hide omikuji_daikichi_half with moveoutbottom
            naomi relieved "Take this half."
            $ inventory.update({"omikuji_daikichi_half":["Half of an omikuji."]})
            show fighter blush
            fighter blush "..."
            show fighter determined
            fighter "I'm glad! Thank you!"
            hide omikuji_daikichi_half2
            show fighter wink
            fighter "Hopefully, the good fortune will let us meet again."
            show fighter happy
            naomi blush "..."
            fighter "See you around!"
            hide fighter with moveoutleft
        "Show sympathy":
            $ inventory.update({"omikuji_daikichi":["A slip of paper predicting good fortune."]})
            naomi troubled "That's too bad."
            naomi thinking "Is there anything I can do for you?"
            show fighter grin
            fighter "Just one of those days!"
            show fighter happy
            fighter "My fortune can't be that bad, to have a pretty girl talk to me."
            naomi blush "..."
            show fighter angry
            fighter "What?! Damn bird just crapped on me!"
            naomi surprised "What?! Are you alright?"
            show fighter wink
            fighter "Yeah don't worry about it, I'm fine!"
            show fighter happy
            fighter "See you around!"
            hide fighter with moveoutleft
    return

label fighter_1_kyo:
    $ fighter_name = "???"
    window hide
    call shrine_zoom_out
    show fighter determined:
        xpos -0.7 yalign 0.5 zoom 1.75
        easein 3.0 xalign 0.5 yalign 0.5 zoom 1.0
    pause
    fighter "Hey, pretty girl."
    show fighter grin
    fighter "Here, take mine."
    show omikuji_daikichi:
        zoom 0.5 xalign 0.8 yalign 0.8
    naomi surprised "Eh? But..."
    show fighter wink
    fighter "And I'll take yours."
    show omikuji_kyo:
        xalign 0.5 zoom 1.0
        easein 1.0 zoom 0.2 xalign 0.5 yalign 0.8
    window hide
    pause
    hide omikuji_kyo
    show fighter grin:
        zoom 0.1 xalign 0.35 yalign 0.6 xzoom -1.0 matrixcolor BrightnessMatrix(-0.5)
    pause
    show fighter happy:
        zoom 1.0 xzoom 1.0 xalign 0.5 matrixcolor BrightnessMatrix(0)
    fighter "...and there. Tied it to the tree."
    menu:
        "Accept with thanks":
            naomi blush "Thank you..."
            hide omikuji_daikichi with moveoutbottom
            $ inventory.update({"omikuji_daikichi":["A slip of paper predicting good fortune."]})
            show fighter angry
            fighter "What?! Damn bird just crapped on me!"
            naomi surprised "What?! Are you alright?"
            show fighter grin
            fighter "Yeah don't worry about it, I'm fine!"
            naomi relieved "If we meet again, please let me return the favor."
            show fighter wink
            fighter "I'll remember that!"
            show fighter happy
            fighter "See you around!"
            hide fighter with moveoutleft
            return
        "Offer half":
            naomi thinking "I have an idea..."
            window hide
            hide omikuji_daikichi
            show fighter surprised
            show omikuji_daikichi_tear:
                zoom 0.5 xalign 0.8 yalign 0.8
            pause
            hide omikuji_daikichi_tear
            show omikuji_daikichi_half:
                xalign 0.75 yalign 0.8 zoom 0.5
            show omikuji_daikichi_half2:
                xalign 0.85 yalign 0.8 zoom 0.5
            naomi happy "Here, take half."
            hide omikuji_daikichi_half with moveoutbottom
            $ inventory.update({"omikuji_daikichi_half":["Half of an omikuji."]})
            naomi happy "We can share the good fortune."
            show fighter blush
            fighter "..."
            show fighter determined
            fighter "I'm glad! Thank you!"
            hide omikuji_daikichi_half2
            show fighter wink
            fighter "Hopefully, the good fortune will let us meet again."
            show fighter happy
            naomi blush "..."
            fighter "See you around!"
            hide fighter with moveoutleft
            return

label omamori_strength:
    show miko happy:
        xalign 0.9
    menu (screen="shrine_choice"):
        miko_counter "A charm that will increase your strength, for 5 yen."
        "Buy." if money >= 5:
            # The one on the counter becomes "sold out" as this one lifts off
            $ o_strength -= 1
            show omamori_strength:
                xpos 0.44 ypos 0.61 anchor (0.0, 0.0) zoom 1.8
                easein 1.0 xalign 0.5 yalign 0.6 zoom 7.0
            pause
            hide omamori_strength with moveoutbottom
            $ money -= 5
            $ inventory.update({"omamori_strength":["A charm that will increase strength."]})
            call screen asakusa_shrine
        "Don't buy.":
            call screen asakusa_shrine

label omamori_money:
    show miko happy:
        xalign 0.9
    menu (screen="shrine_choice"):
        miko_counter "A charm that will increase your luck for wealth, for 5 yen."
        "Buy." if money >= 5:
            # The one on the counter becomes "sold out" as this one lifts off
            $ o_money -= 1
            show omamori_money:
                xpos 0.53 ypos 0.61 anchor (0.0, 0.0) zoom 1.8
                easein 1.0 xalign 0.5 yalign 0.6 zoom 7.0
            pause
            hide omamori_money with moveoutbottom
            $ money -= 5
            $ inventory.update({"omamori_money":["A charm that will increase luck for wealth."]})
            call screen asakusa_shrine
        "Don't buy.":
            call screen asakusa_shrine

label omamori_love:
    show miko happy:
        xalign 0.9
    menu (screen="shrine_choice"):
        miko_counter "A charm that will increase your luck in love, for 5 yen."
        "Buy." if money >= 5:
            # The one on the counter becomes "sold out" as this one lifts off
            $ o_love -= 1
            show omamori_love:
                xpos 0.61 ypos 0.61 anchor (0.0, 0.0) zoom 1.8
                easein 1.0 xalign 0.5 yalign 0.6 zoom 7.0
            pause
            hide omamori_love with moveoutbottom
            $ money -= 5
            $ inventory.update({"omamori_love":["A charm that will increase luck in love."]})
            call screen asakusa_shrine
        "Don't buy.":
            call screen asakusa_shrine

label omamori_charisma:
    show miko happy:
        xalign 0.9
    menu (screen="shrine_choice"):
        miko_counter "A charm that will increase your charisma, for 5 yen."
        "Buy." if money >= 5:
            # The one on the counter becomes "sold out" as this one lifts off
            $ o_charisma -= 1
            show omamori_charisma:
                xpos 0.7 ypos 0.61 anchor (0.0, 0.0) zoom 1.8
                easein 1.0 xalign 0.5 yalign 0.6 zoom 7.0
            pause
            hide omamori_charisma with moveoutbottom
            $ money -= 5
            $ inventory.update({"omamori_charisma":["A charm that will increase charisma."]})
            call screen asakusa_shrine
        "Don't buy.":
            call screen asakusa_shrine

label omamori_intelligence:
    show miko happy:
        xalign 0.9
    menu (screen="shrine_choice"):
        miko_counter "A charm that will increase your intelligence, for 5 yen."
        "Buy." if money >= 5:
            # The one on the counter becomes "sold out" as this one lifts off
            $ o_intelligence -= 1
            show omamori_intelligence:
                xpos 0.78 ypos 0.61 anchor (0.0, 0.0) zoom 1.8
                easein 1.0 xalign 0.5 yalign 0.6 zoom 7.0
            pause
            hide omamori_intelligence with moveoutbottom
            $ money -= 5
            $ inventory.update({"omamori_intelligence":["A charm that will increase intelligence."]})
            call screen asakusa_shrine
        "Don't buy.":
            call screen asakusa_shrine

label omamori_job:
    show miko happy:
        xalign 0.9
    menu (screen="shrine_choice"):
        miko_counter "A charm that will increase your job performance, for 5 yen."
        "Buy." if money >= 5:
            # The one on the counter becomes "sold out" as this one lifts off
            $ o_job -= 1
            show omamori_job:
                xpos 0.86 ypos 0.61 anchor (0.0, 0.0) zoom 1.8
                easein 1.0 xalign 0.5 yalign 0.6 zoom 7.0
            pause
            hide omamori_job with moveoutbottom
            $ money -= 5
            $ inventory.update({"omamori_job":["A charm that will increase job performance."]})
            call screen asakusa_shrine
        "Don't buy.":
            call screen asakusa_shrine

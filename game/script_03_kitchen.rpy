label kitchen_start:
    scene bg kitchen with dissolve

    $ dishes = ready_dishes()
    if dishes:
        $ dish_name = dishes[0]
        $ intro = "kitchen_intro_" + dish_name.lower()

        if not flag(intro + "_seen") and renpy.has_label(intro):
            call expression intro
            $ set_flag(intro + "_seen")
        else:
            naomi thinking "Let's try the [dish_name!l] again."

    jump kitchen

label kitchen_intro_steak:
    naomi thinking "I have to come up with a new menu item for the cafe."
    naomi troubled "Something that foreign guests recognise..."
    naomi pain "But locals feel at home with."
    naomi troubled "..."
    naomi thinking "Let's start with foreign guests. What do they eat?"
    naomi surprised "...Steak."
    naomi troubled "But locals wouldn't eat beef, would they?"
    naomi troubled "..."
    naomi thinking "But the beef hotpot down the road has long lines every day."
    naomi angry "Locals do eat beef, just with Japanese condiments."
    naomi happy "That's it!"
    naomi happy "A steak, but with a Japanese twist."
    naomi happy "Let's see what we have."
    return

# Add the rest when their scenes are written:
# label kitchen_intro_katsudon:
# label kitchen_intro_curry:
# label kitchen_intro_omurice:

label kitchen:
    $ day_display = False
    $ pot = []
    $ kitchen_label = None
    $ kitchen_holding = None
    # Show every ingredient's name briefly, only the first time the kitchen opens
    $ first_visit = not flag("kitchen_labels_seen")
    $ set_flag("kitchen_labels_seen")
    call screen kitchen(first_visit)
    if _return == "leave":
        jump after_kitchen

    $ result = try_recipe()
    $ pot = []

    show bg kitchen:
        xsize 1920
        ysize 1080
    if result == "not_yet":
        naomi thinking "It's good... but it's not what the café needs."
    elif result == "known":
        naomi "We already serve this."
    elif result == "sold":
        naomi troubled "(This recipe belongs to Fujiya now.)"
    elif result:
        show kitchen_bowl at bowl_spot
        call expression "cooking_" + result.lower()
        hide kitchen_bowl
        show screen dish_reveal(result)
        # Hide the text box and wait for a click, so the player can see the dish
        window hide
        pause
        call expression "unlock_" + result.lower()
        hide screen dish_reveal
        jump after_kitchen
    else:
        naomi troubled "...No. That's not it."
    jump kitchen

label cooking_steak:
    naomi thinking "Butter first..."
    naomi thinking "Then the soy sauce."
    naomi sleepy "(This smell...)"
    show text "{color=#ffffff}'Thanks for staying back with me.'{/color}":
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    hide text with dissolve
    naomi troubled "(Someone said that to me...)"
    naomi troubled "(Who...?)"
    $ write_memory("'Thanks for staying back with me.' Someone said that to me once. Who?")
    naomi surprised "Ah, the steak!"
    return

label unlock_steak:
    naomi happy "This is it."
    naomi thinking "A steak, cooked in butter, like how foreign guests know it."
    naomi happy "But with onions and soy sauce, like the beef hotpot that locals love."

    # Kirako tries it first
    hide screen dish_reveal
    show bg caferight
    show kirako happy
    show cafetableright
    show steak zorder 3.0:
        xalign 0.5 yalign 1.0 zoom 0.5
    with fade
    pause
    kirako "I could smell that from upstairs, dear."
    naomi happy "You're just in time. Try it!"
    show kirako pout
    kirako "Steak? In my café?"
    kirako "..."
    naomi troubled "Is it bad?"
    kirako "..."
    show kirako happy
    kirako "It tastes new. But familiar, too."
    naomi relieved "(That's exactly what I wanted.)"
    show kirako wink
    kirako "So? Who's it for?"
    naomi blush "F-for the customers!"
    kirako "Of course, dear."
    hide steak with dissolve
    call kirako_move_talk
    hide kirako with moveoutleft
    naomi blush "..."
    naomi thinking "(Now I just need to put it on the menu.)"
    naomi smirk "(Let's see if he calls this 'the same'.)"
    return

label after_kitchen:
    $ day_display = True
    call end_activity("kitchen_afternoon", "kitchen_evening")

label kitchen_afternoon:
    scene bg cafeleft with dissolve
    menu:
        naomi thinking "What should I do this afternoon?"
        "Try new recipe" if kitchen_open():
            jump kitchen_start
        "Work a shift":
            jump work_cafe_shift
        "Go out":
            jump asakusa_small

label kitchen_evening:
    naomi happy "Alright, I think that's enough for today."
    jump evening_time
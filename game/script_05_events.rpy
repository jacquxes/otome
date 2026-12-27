label doctor_movie:
    scene bg cafeleft with dissolve
    menu:
        naomi thinking "I need to head to the movie soon."
        "Change clothes":
            naomi thinking "I'll change clothes quickly."
            window hide
            show screen wardrobe
            naomi happy "I'm ready."
        "Head out":
            naomi happy "I'm ready."
    # At movies
    stop music fadeout 3.0
    hide cafetableright
    hide bg caferight
    show bg movie
    with fade
    show doctor indifferent:
        xalign 0.5
    naomi troubled "Sorry, did you wait long?"
    show doctor happyside
    doctor "I just arrived myself."
    if naomi_dress == "dress_prim":
        show doctor blush
        doctor "Oh... What a cute dress."
        naomi blush "Thank you."
    show doctor happyside
    doctor "Shall we?"
    naomi happy "Let's go!"
    scene bg movie theatre with Fade(2.0,0.5,2.0)
    play music "<from 604 to 615>scary.mp3"
    naomi troubled "(This movie is interesting, but...)"
    naomi pain "(The suspense is unbearable!)"
    stop music fadeout 3
    if naomi_dress == "dress_prim":
        window hide
        show doctor_cutscene_2 with Fade(2.0,0.5,2.0)
        play music "<from 630 to 640>scary.mp3"
        pause
        naomi blush "(His hand is so warm...)"
        stop music fadeout 3
        window hide
        hide doctor_cutscene_2
        show bg movie 
        with Fade(2.0,0.5,2.0)
        show doctor concerned:
            xalign 0.5
        doctor "Are you alright?"
        show doctor bummed
        doctor "I should have checked the movie first before inviting you."
        naomi relieved "I'm fine."
        naomi blush "Thanks for holding my hand."
        if doctor_courage > 2:
            show doctor thinking
            doctor "That's not it."
            naomi troubled "?"
            show doctor happyside
            doctor "I didn't hold your hand because you were scared."
            naomi blush "..."
            show doctor happy:
                zoom 1.0 xalign 0.5 yalign 0.0
                ease 2.0 zoom 1.5 yalign 0.1
            doctor "I held your hand because..."
            show doctor happy:
                zoom 1.5 yalign 0.1
            doctor "I just wanted to."
            image doctor glitched2:
                glitch("doctor happy")
                pause 0.1
                glitch("doctor happy",offset=60,randomkey=None)
                pause 0.1
                glitch("doctor happy")
                pause 0.1
                "doctor happy"
            show doctor glitched2:
                zoom 1.5 yalign 0.1
            naomi surprised "('...just wanted to..')"
            $ write_memory("'I just wanted to.' I've heard him say that before. But when?")
            show bg movie as bg_copy at atl_dizzy
            show doctor glitched2:
                zoom 1.5 yalign 0.1
            if persistent.haptics_enabled:
                $ renpy.vibrate(0.5)
            naomi pain "Ngh!" with vpunch
            show doctor concerned:
                zoom 1.5 yalign 0.1
                easeout 0.5 zoom 2.0 yalign 0.2
            doctor "Naomi!"
            doctor "Are you alright?"
            naomi troubled "Yes..."
            show doctor concerned:
                ease 1.0 zoom 1.5 yalign 0.15
            doctor "I'll take you home."
        else:
            show doctor happyside
            doctor "If you ever feel scared, I'll be here to hold your hand again."
            naomi blush "Is that a promise?"
            show doctor happy
            doctor "As long as you'll keep me beside you."
            naomi blush "..."
            doctor "Let me walk you home."
        # Back home
        hide bg movie
        show bg bedroom
        with fade
        show cat neutral with moveinbottom
        cat "How was the movie?"
        naomi blush "Interesting."
        show cat huff
        cat "Huh."
        show cat happy
        cat "Good night."
        hide cat with moveoutbottom
        if doctor_courage > 2:
            naomi blush "(...He wanted to hold my hand.)"
            $ doctor_dream = True
        $ doctor_event = False
        $ doctor_ending = True
    else:
        window hide
        show bg movie with Fade(2.0,0.5,2.0)
        show doctor concerned
        doctor "Are you alright?"
        show doctor bummed
        doctor "I should have checked the movie first before inviting you."
        naomi relieved "I'm fine."
        show doctor happyside
        doctor "That's good."
        doctor "Thanks for spending your afternoon with me."
        naomi happy "I had fun too. Thanks for inviting me!"
        doctor "I'll see you around then."
        naomi happy "Yes, see you!"        
        # Back home
        hide bg movie
        show bg bedroom
        with fade
        show cat neutral with moveinbottom
        cat "How was the movie?"
        naomi troubled "Interesting, but a little scary."
        show cat huff
        cat "Huh."
        hide cat with moveoutbottom
        $ doctor_event = False
    if musician_event == 3:
        jump musician_tower
    else:
        scene bg cafeleft with fade
        naomi sleepy "It's been a long day. I'll head to bed."
        jump evening_time



### what we gonna do she cant dream about two guys on the same night
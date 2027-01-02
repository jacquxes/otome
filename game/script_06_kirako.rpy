## The Kirako endings ##########################################################
## For players who finished neither Hideo's nor Yujiro's story. Jumped to from
## next_morning, after last_day_goodbyes.
##
## She can only wake up if she has the key Maachan brings her (script_05_kirako.rpy).
## Then he comes back just before she leaves, and there's one last choice:
##
##   "I want to go home"            -> kirako_ending_irl   (she wakes up)
##   "I have to bring him back"     -> maachan_chase       (then the train)
##   no key                         -> the train
##
## The check is in going_home, so it's the same after Hideo's and Yujiro's ordinary
## endings. (Until 2 Jan 2027 she needed 3 points or more with two people instead.)
##
## Naomi only stays if she has 6 points or more with someone. In every ordinary
## ending, Hideo's and Yujiro's too, she takes the train: going_home, at the end.

define station_master = Character("Station Master", color="#000000")

init python:

    # 5 customers or more, or Yujiro's story has made the cafe safe
    def kirako_cafe_well():
        return (cafe_health >= CAFE_BUSY or flag("merchant_sold_recipe")
            or flag("merchant_father_approved"))

label kirako_last_evening:
    stop music fadeout 3.0
    scene bg caferight_empty
    show cafetableright zorder 3.0
    show kirako happy
    with Fade(2.0,0.5,0.5)
    kirako "Sit with me, dear. These sums won't do themselves."
    naomi troubled "Maachan still isn't back."
    kirako "Maachan knows the way home."
    show kirako pout
    kirako "Now. Rent. Flour. Eggs..."
    window hide
    pause
    if kirako_cafe_well():
        kirako "That can't be right. I'll count it again."
        naomi troubled "Is it bad?"
        show kirako happy
        kirako "...We're staying open, Naomi."
        naomi happy "..."
    else:
        kirako "..."
        show kirako happy
        kirako "Well! We had some lovely cake, didn't we?"
        naomi troubled "Kirako... I'm sorry."
        kirako "Whatever for? It was a lovely month."
    jump kirako_ending_home

# ============================================
# 1. SHE WAKES UP
# ============================================
# Jumped to from going_home, if she has the key
label maachan_last_choice:
    show kirako happy:
        zoom 1.0
        linear 0.5 xalign 0.2
    show cat neutral zorder 4.0 with moveinright
    cat "Meow."
    naomi surprised "Maachan!"
    naomi troubled "(He's stopped in the doorway.)"
    naomi thinking "(The key's in my pocket. I'm holding on to it.)"
    menu:
        naomi pain "(My feet want to run.)"
        "I have to bring him back":
            jump maachan_chase
        "I want to go home":
            jump kirako_ending_irl

# She runs after him, like in the opening, and never catches up
label maachan_chase:
    naomi pain "I have to bring him back!"
    show cat scared zorder 4.0
    play sound "<from 1 to 2>cat_yowl.mp3"
    cat "Mew!"
    hide cat with moveoutright
    naomi surprised "Maachan, wait!"
    window hide
    scene black with Dissolve(0.5)
    naomi pain "(Past the tram stop. Past the shrine.)"
    naomi pain "(He's always just ahead of me.)"
    window hide
    pause
    naomi troubled "(...He's gone.)"
    scene bg caferight_empty
    show cafetableright zorder 3.0
    show kirako pout
    with Fade(1.0,0.5,0.5)
    kirako "You're all out of breath, dear."
    show kirako happy
    kirako "Maachan knows the way home. And you've a train to catch."
    jump going_home_train

label kirako_ending_irl:
    # The opening, turned around: she stops chasing, and the cat comes to her
    naomi troubled "I want to go home."
    cat "..."
    naomi relieved "(So I'm not going to chase you.)"
    naomi thinking "(I hold out my hand. And I wait.)"
    window hide
    show cat happy zorder 4.0:
        zoom 1.0
        ease 1.5 xalign 0.6
    pause 2.0
    cat "Meow."
    naomi happy "There you are."
    # kirako glitched2 is in last_day_breakfast
    show kirako glitched2:
        zoom 1.0 xalign 0.2
    kirako "There you are, Naomi."

    # Waking sequence (same shape as musician_ending_irl)
    $ day_display = False
    window hide
    scene black with Pixellate(2.0,5)
    # Everything from the month, in order: the cake, the light in the hallway,
    # the two doors, the basket, the promise (script_05_kirako.rpy)
    show text "{color=#ffffff}'I made too much, dear.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}The lady next door. She always made too much.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    # As at breakfast (last_day_breakfast)
    show text "{color=#ffffff}'Cake for breakfast? Who's going to stop us?'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}A light in the hallway, however late I got home.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}Two doors, side by side. Maachan, sitting outside mine.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'Could you take Maachan to the vet for me?'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}'You're the only one who can get Maachan into that basket.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}I'll bring Maachan back before tea.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}I only let go for a second.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    # The opening
    show text "{color=#ffffff}My shoes pound against the road.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}Then there was nothing.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}What was her name?{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'I'm Kirako!'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    # The key he brought her (maachan_key)
    show text "{color=#ffffff}A key turns in the door of 202.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}I'm home.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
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
    show kirako pout zorder 1:
        zoom 2.0 yalign 0.0 xalign 0.1
    show expression Text("Kirako...", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.5 yalign 0.8
    pause
    hide black1
    hide black2
    hide text
    show kirako happy zorder 1:
        zoom 2.0 yalign 0.0 xalign 0.1
    show expression Text("'Naomi! Bless me, you're awake!'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("Where...am I?", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    show kirako pout zorder 1:
        zoom 2.0 yalign 0.0 xalign 0.1
    show expression Text("'The hospital, dear. You've been out for two days.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("Maachan...?", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    show kirako wink zorder 1:
        zoom 2.0 yalign 0.0 xalign 0.1
    show expression Text("'Shh. Don't tell the nurses.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    hide text
    show cat happy zorder 1:
        xalign 0.85
    with moveinbottom
    show expression Text("'Meow.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.5 yalign 0.8
    pause
    hide cat with moveoutbottom
    show kirako pout zorder 1:
        zoom 2.0 yalign 0.0 xalign 0.1
    show expression Text("I said I'd bring Maachan back.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    show expression Text("'And you did, dear.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("'The vet brought you both in.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("'I should never have asked you to go.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("I'd do it again.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    show expression Text("I had a dream about you. You had a cafe.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("'...I've always wanted one.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show kirako happy zorder 1:
        zoom 2.0 yalign 0.0 xalign 0.1
    show expression Text("'Was it any good?'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("The cake was.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    show kirako pout zorder 1:
        zoom 2.0 yalign 0.0 xalign 0.1
    show expression Text("'I've been talking to you for two days.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("'I didn't think you could hear.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    # The glitches: at breakfast on the last day, she heard the real Kirako
    show expression Text("You told me I didn't have to chase anymore.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show kirako wink zorder 1:
        zoom 2.0 yalign 0.0 xalign 0.1
    show expression Text("'Rest, dear. I'll go get the doctor.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    scene black with Dissolve(2.0)

    # A few months later
    play music "<from 1 to 79.5>spring.mp3" fadein 3 loop
    show text "{color=#ffffff}A few months later, Kirako opened a small cafe.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}I help out on Sundays.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    # Hideo and Yujiro, as she knows them in real life
    show text "{color=#ffffff}Someone I knew at school came in for pudding, with a shamisen on his back.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}My senior from work ordered a coffee. He said it tasted the same as everyone else's.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}He came back the next day.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    hide text
    # Final cutscene: cake for breakfast again, for real. A small zoom out,
    # so everyone is in view from the start
    show kirako_cutscene:
        xalign 0.48 yalign 0.6 zoom 1.2
        pause 2.0
        ease 7.0 zoom 1.0
    with Fade(2.0,0.5,0.5)
    pause
    show expression Text("Maachan has the best seat.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.5 yalign 0.93
    with dissolve
    pause
    hide text
    stop music fadeout 3
    call notebook_ending("kirako", awake=True)
    show text "{color=#ffffff}Thank you for playing!{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with Fade(2.0,0.5,0.5)
    pause
    $ renpy.full_restart()

# ============================================
# 2. SHE GOES HOME
# ============================================
label kirako_ending_home:
    if kirako_cafe_well():
        naomi relieved "You don't have to close!"
        show kirako pout
        kirako "And you won't be here to see it."
        naomi troubled "..."
        show kirako happy
        kirako "I'll keep your room just as it is, dear."
    call going_home

# ============================================
# THE TRAIN
# ============================================
# The end of every ordinary ending. char is who she thinks of at the station:
#   call going_home              -> Kirako's
#   call going_home("musician")
#   call going_home("merchant")
# Who she thinks of at the station. Kept here because maachan_last_choice jumps
default going_home_char = None

label going_home(char=None):
    $ going_home_char = char
    stop music fadeout 3.0
    if not renpy.showing("kirako"):
        show kirako happy with dissolve
    else:
        show kirako happy
    kirako "Hana-chan will be so glad to have you back."
    naomi relieved "I'll write to you."
    show kirako wink
    kirako "You'd better, dear."

    # After an evening with Kirako, she has already said this (kirako_last_evening)
    if going_home_char:
        naomi troubled "I never said goodbye to Maachan."
        show kirako happy
        kirako "Maachan knows the way home."
    else:
        naomi troubled "(I never said goodbye to Maachan.)"
    window hide
    pause

    # With the key, he comes back before she can leave. Without it, he doesn't
    if has_key():
        jump maachan_last_choice

# Also jumped to from maachan_chase
label going_home_train:
    # At the station. The zoom hides the white edge of the picture
    scene bg station:
        xalign 0.5 yalign 0.5 zoom 1.1
    with Fade(2.0,0.5,0.5)
    station_master "Where to, miss?"
    naomi happy "Home, please."
    station_master "And where's that?"
    naomi troubled "..."
    window hide
    pause
    naomi relieved "(It'll come to me on the way.)"

    # What she leaves behind
    if going_home_char == "merchant":
        naomi thinking "(That empty desk, next to his...)"
        naomi troubled "(Why does it feel like it was mine?)"
    elif going_home_char == "musician" and flag("musician_stays_cellist"):
        if flag("musician_gave_ticket"):
            naomi thinking "(Hideo's concert is in a month.)"
            window hide
            show ticket_front_new zorder 4:
                xalign 0.6 yalign 0.6 zpos 0 zoom 0.5
                easein 1.0 xalign 0.5 yalign 0.7 zpos 400 zoom 1.0
            pause
            naomi thinking "(There are notes on the back, in pencil.)"
            naomi troubled "(It's our song. It stops halfway.)"
            hide ticket_front_new with dissolve
        naomi troubled "(Why does it feel like I'm missing something important?)"
    elif going_home_char == "musician":
        naomi thinking "(Eight people, and an empty chair.)"
        # She told him she'd hum it on the train (musician_ending)
        naomi troubled "(...How did the song go?)"
    elif kirako_cafe_well():
        naomi relieved "(The cafe's staying open.)"
        naomi troubled "(So why do I feel like I'm still chasing something?)"

    if has_key():
        naomi thinking "(The key's still in my pocket.)"
        naomi troubled "(Which door does it open?)"

    show cat neutral with moveinright
    cat "Meow."
    naomi surprised "(Maachan? All the way here?)"
    window hide
    pause
    naomi troubled "(...Maachan isn't coming with me.)"
    $ day_display = False
    window hide
    scene black with Dissolve(2.0)
    show text "{color=#ffffff}The train pulls away. One by one, the lights go out.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    # The last line of the opening
    show text "{color=#ffffff}Then there is nothing.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    hide text with dissolve
    # They aren't together, so only the "???" page
    call notebook_ending()
    show text "{color=#ffffff}Game over.{/color}" zorder 11:
        xalign 0.5 yalign 0.5
    with Fade(2.0,0.5,0.5)
    pause
    $ renpy.full_restart()

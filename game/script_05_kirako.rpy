## Kirako and Maachan's story ##################################################
## Five scenes with a choice, then a key. Together they lead to the Kirako ending
## (script_06_kirako.rpy).
##
##   Kirako's scenes play by themselves. On Maachan's nights he's on the bed, and
##   the player taps him. If she goes to bed without tapping him, he's there again
##   the next night.
##
##   The better choice is always the same kind:
##     Kirako:  stay with her    (not only a polite thank you)
##     Maachan: about Naomi      (not about the cat)
##
##   Each better choice is one paw print (kirako_points). With 4 or 5, Maachan
##   brings the key on his last night. Without the key she can't wake up with them.

# ---- ALL THE DATES ARE HERE ----
# (label, the earliest date, when). Always in this order, and never two in one day.
# A scene waits for the next day if Hideo or Yujiro has something big that evening.
define KIRAKO_STORY = [
    ("kirako_cake",     4,  "evening"),
    ("maachan_night_1", 8,  "night"),
    ("kirako_sums",     12, "evening"),
    ("maachan_night_2", 16, "night"),
    ("maachan_night_3", 20, "night"),
    ("kirako_basket",   23, "morning"),
    ("maachan_key",     25, "night"),
]
# The basket is skipped after this date, so that there's still a night for the key
define KIRAKO_BASKET_LAST = 26
# How many paw prints she needs for the key
define KIRAKO_KEY_POINTS = 4

# The next scene in the list, and the date of the last one
default kirako_story_step = 0
default kirako_story_day = 0
# Paw prints. Not in relationship_points, because that one also counts for the cafe
default kirako_points = 0
# Is Maachan on the bed tonight? Only set in evening_time
default maachan_tonight = False

init python:

    # Is the next scene for now? when = "morning", "evening" or "night"
    def kirako_story_due(when):
        today = calendar_today()
        step = kirako_story_step
        if step < len(KIRAKO_STORY) and KIRAKO_STORY[step][0] == "kirako_basket" and today > KIRAKO_BASKET_LAST:
            store.kirako_story_step = step = step + 1
        if step >= len(KIRAKO_STORY) or kirako_story_day == today:
            return False
        label, date, time = KIRAKO_STORY[step]
        if label == "maachan_key" and kirako_points < KIRAKO_KEY_POINTS:
            return False
        return time == when and today >= date

    def kirako_story_label():
        return KIRAKO_STORY[kirako_story_step][0]

    def kirako_story_done():
        store.kirako_story_step += 1
        store.kirako_story_day = calendar_today()

    # Hideo or Yujiro has an evening of their own: the show, the cafe night,
    # the concert, the dance or the date
    def kirako_story_busy():
        return (bool(calendar_on(calendar_today())) or musician_cafe_night_today()
            or musician_concert_today() or musician_visit_today())

    def add_paw():
        store.kirako_points = min(kirako_points + 1, 5)

    # She has the key to 202
    def has_key():
        return "key_front" in inventory

## The sign for a better choice: two paw prints, one after the other ###########
##   show screen maachan_sign
##   show screen maachan_sign(1000, 250)     -> the same, somewhere else

# The empty edge leaves room for the glow
image maachan_paw_wide = Fixed(Transform("maachan_paw", align=(0.5, 0.5)), xysize=(360, 360))
image maachan_paw_bright = Transform("maachan_paw_wide", matrixcolor=ColorizeMatrix("#ff9a1f", "#ffffff"))
image maachan_paw_ink = Transform("maachan_paw_wide", matrixcolor=ColorizeMatrix("#c96f12", "#ffffff"))
image maachan_paw_flash = Fixed(
    At(Transform("maachan_paw_bright", blur=16), note_fade), "maachan_paw_ink",
    At("maachan_paw_bright", note_fade), xysize=(360, 360))

transform paw_step(x, y, turn, wait=0.0):
    anchor (0.5, 0.5) xpos x ypos y rotate turn zoom 0.62 alpha 0.0
    pause wait
    easeout 0.12 zoom 0.5 alpha 1.0
    pause 2.0
    ease 0.9 alpha 0.0

screen maachan_sign(x=1330, y=330):
    on "show" action Play("sound", "maachan_paw.mp3")
    add "maachan_paw_flash" at paw_step(x, y, 12)
    add "maachan_paw_flash" at paw_step(x + 95, y - 100, 26, 0.22)
    timer 3.6 action Hide("maachan_sign")

## The key, up close. Tap to turn it over, tap again to put it away ############
##   call screen key_look(story=True)   -> the night he brings it
##   Show("key_look")                   -> from the bag

transform key_rise:
    anchor (0.5, 0.5) pos (0.5, 0.56) zoom 0.5 alpha 0.0
    easein 0.8 ypos 0.47 zoom 0.85 alpha 1.0

transform key_turned:
    anchor (0.5, 0.5) pos (0.5, 0.47) xzoom 0.0 zoom 0.85
    easein 0.25 xzoom 1.0

screen key_look(story=False):
    modal True
    zorder 6
    default turned = False
    add Solid("#1a100acc")
    if turned:
        add "images/inventory/key_back.webp" at key_turned
    else:
        add "images/inventory/key_front.webp" at key_rise
        if "key" not in explored:
            add "gui/drag_hand.png" at tap_hand(1030, 560)
    button:
        xysize (1920, 1080)
        background None
        if not turned:
            action [Function(mark_explored, "key"), SetScreenVariable("turned", True)]
        elif story:
            action Return()
        else:
            action Hide("key_look")

# ============================================
# KIRAKO 1: THE CAKE (from the 4th, evening)
# ============================================
# Called from evening_time
label kirako_cake:
    $ kirako_story_done()
    scene bg bedroom with dissolve
    naomi surprised "(Someone's at the door.)"
    show kirako happy zorder 3.0 with moveinleft
    kirako "I made too much, dear."
    naomi thinking "(She's holding a plate, with a cloth over it.)"
    menu:
        naomi happy "Is that cake?"
        "I'll have it for breakfast":
            $ write_note("kirako", "Kirako brought up some cake. Saved it for breakfast.")
            naomi relieved "Thank you. I'll have it for breakfast."
            show kirako wink
            kirako "Cake for breakfast? Good girl."
        "Share it with me?":
            $ add_paw()
            $ write_note("kirako", "Kirako brought up some cake. We shared it.", True)
            naomi relieved "Share it with me?"
            show kirako pout
            kirako "Oh, I've had plenty."
            naomi smirk "You haven't sat down all day."
            window hide
            show expression "images/cafe/Cake.webp" as night_cake zorder 4.0:
                xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
                easein 1.0 ypos 0.7 zpos 0
            pause
            show kirako happy
            show screen maachan_sign
            kirako "...Just a small slice, then."
            hide night_cake with dissolve
    show kirako happy
    kirako "Sleep well, dear."
    hide kirako with moveoutleft
    naomi relieved "(She always makes too much.)"
    naomi troubled "(...Always? I only just got here.)"
    return

# ============================================
# KIRAKO 2: THE SUMS (from the 12th, evening)
# ============================================
# Called from evening_time
label kirako_sums:
    $ kirako_story_done()
    # Darker than in the day
    scene bg caferight_empty:
        matrixcolor TintMatrix("#8a7fa6")
    show cafetableright zorder 3.0:
        matrixcolor TintMatrix("#8a7fa6")
    with fade
    naomi surprised "(There's still a light on.)"
    show kirako pout with dissolve
    kirako "Rent. Flour. Eggs..."
    naomi troubled "Kirako? It's late."
    show kirako happy
    kirako "Go on up, dear. I'm only counting."
    menu:
        naomi thinking "(The sink's still full of cups.)"
        "Don't stay up too late":
            $ write_note("kirako", "Kirako was up late doing the sums. Told her not to stay up too long.")
            naomi relieved "Don't stay up too late."
            show kirako wink
            kirako "I wouldn't dream of it."
            hide kirako with dissolve
            naomi thinking "(I can still hear her counting from the stairs.)"
        "I'll wash up while you count":
            $ add_paw()
            $ write_note("kirako", "Kirako was up late doing the sums. Washed the cups while she counted.", True)
            naomi happy "I'll wash up while you count."
            show kirako pout
            # She says this again in the last-day memory (last_day_goodbyes)
            kirako "You don't have to do this for me, dear."
            naomi smirk "The cups won't wash themselves."
            window hide
            pause
            show kirako happy
            show screen maachan_sign
            kirako "...Now you've made me lose count."
            naomi relieved "Then start again. There are plenty of cups."
            hide kirako with dissolve
    return

# ============================================
# THE BASKET (from the 23rd, a weekday morning)
# ============================================
# Called from next_morning. No choice
label kirako_basket:
    $ kirako_story_done()
    show table_left zorder 2.0:
        xalign 1.0 yalign 1.0 zoom 0.5
    show cat huff zorder 3.0:
        xalign 1.0
    with moveinright
    cat "Meow."
    show kirako pout:
        xalign 0.3
    with moveinleft
    kirako "Off the table, Maachan."
    # kirako glitched2 is in last_day_breakfast
    show kirako glitched2:
        xalign 0.3
    kirako "You're the only one who can get Maachan into that basket."
    naomi surprised "What basket?"
    show kirako pout:
        xalign 0.3
    kirako "Basket? What basket, dear?"
    hide cat with moveoutright
    hide kirako with moveoutleft
    hide table_left with dissolve
    naomi troubled "(Why do I remember how heavy it is?)"
    $ write_note("kirako", "Kirako said something about a basket. Then she said she hadn't.")
    return

# ============================================
# MAACHAN'S NIGHTS
# ============================================
# The player taps him on the bed (screen bedroom)
label maachan_tapped:
    $ maachan_tonight = False
    $ mark_explored("bed_cat")
    scene bg bedroom
    show bedroom_dresser:
        zoom 0.5 xpos 1119 ypos 262
    show bedroom_bed:
        zoom 0.5 xalign 0.0 yalign 1.0
    show cat neutral zorder 3.0:
        xalign 0.5
    with dissolve
    call expression kirako_story_label()
    $ kirako_story_done()
    scene bg bedroom
    call screen bedroom

# He goes: it wasn't what he meant
label maachan_leaves:
    show cat neutral
    cat "..."
    show cat eyeroll
    cat "Meow."
    hide cat with moveoutbottom
    return

# Before and after a memory: white words on black, without the date
label maachan_memory:
    $ day_display = False
    window hide
    scene black with Pixellate(2.0, 5)
    return

label maachan_memory_over:
    hide text with dissolve
    $ day_display = True
    scene bg bedroom
    show bedroom_dresser:
        zoom 0.5 xpos 1119 ypos 262
    show bedroom_bed:
        zoom 0.5 xalign 0.0 yalign 1.0
    show cat happy zorder 3.0:
        xalign 0.5
    with Fade(0.5, 0.0, 1.0)
    return

# 1. From the 8th: he looks at her
label maachan_night_1:
    cat "Meow."
    naomi happy "You again. That's my side of the bed."
    cat "..."
    naomi thinking "(He's just looking at me.)"
    menu:
        naomi troubled "(What is it?)"
        "Are you hungry?":
            $ write_note("kirako", "Maachan was on my bed. Asked him if he was hungry.")
            naomi relieved "Are you hungry?"
            call maachan_leaves
            naomi thinking "(...I don't think that was it.)"
        "I feel like I've forgotten something":
            $ add_paw()
            $ write_note("kirako", "Maachan was on my bed. Told him I feel like I've forgotten something.", True)
            naomi troubled "I feel like I've forgotten something."
            show cat happy
            show screen maachan_sign
            cat "Meow."
            naomi relieved "(He's leaning on my arm. He's warm.)"
            call maachan_memory
            show text "{color=#ffffff}Keys in my hand. A long day.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            # Also in the last-day memory (last_day_goodbyes)
            show text "{color=#ffffff}Something soft brushes past my ankles.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            call maachan_memory_over
            $ write_clue("kirako", 1)
            naomi surprised "...Have you done that before?"
            cat "Meow."
            hide cat with moveoutbottom
    return

# 2. From the 16th: he looks at the mirror
label maachan_night_2:
    cat "Meow."
    naomi relieved "Good evening to you too."
    cat "..."
    naomi thinking "(He isn't looking at me. He's looking at the mirror.)"
    naomi surprised "(...At me, in the mirror.)"
    menu:
        naomi troubled "(She looks tired.)"
        "That's you in there":
            $ write_note("kirako", "Maachan kept looking at the mirror. Showed him which one was him.")
            naomi happy "See? That's you in there."
            call maachan_leaves
            naomi thinking "(...I don't think that was it.)"
        "I don't quite know her either":
            $ add_paw()
            $ write_note("kirako", "Maachan kept looking at me in the mirror. Told him I don't quite know her either.", True)
            naomi troubled "I don't quite know her either."
            show cat happy
            show screen maachan_sign
            cat "Meow."
            naomi thinking "(The lamp flickers. For a moment, it's a different light.)"
            call maachan_memory
            show text "{color=#ffffff}A hallway at night.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            show text "{color=#ffffff}Someone left a light on for me.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            call maachan_memory_over
            $ write_clue("kirako", 2)
            naomi troubled "(That isn't this house.)"
            cat "Meow."
            hide cat with moveoutbottom
    return

# 3. From the 20th: he watches the door
label maachan_night_3:
    cat "..."
    naomi relieved "No hello tonight?"
    cat "..."
    naomi thinking "(He's watching the door. He hasn't moved.)"
    menu:
        naomi troubled "(There's nobody there.)"
        "Do you want to go out?":
            $ write_note("kirako", "Maachan was watching the door. Opened it for him.")
            naomi relieved "Do you want to go out?"
            call maachan_leaves
            naomi thinking "(...I don't think that was it.)"
        "I'm waiting for something, too":
            $ add_paw()
            $ write_note("kirako", "Maachan was watching the door. Told him I'm waiting for something, too.", True)
            naomi troubled "I'm waiting for something, too."
            naomi thinking "I just don't know what it is."
            show cat happy
            show screen maachan_sign
            cat "Meow."
            naomi relieved "(We watch the door together.)"
            call maachan_memory
            show text "{color=#ffffff}Two doors, side by side.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            show text "{color=#ffffff}Someone small, sitting outside mine.{/color}":
                xalign 0.5 yalign 0.5
            with dissolve
            pause
            call maachan_memory_over
            $ write_clue("kirako", 3)
            naomi surprised "...You were waiting for me."
            cat "Meow."
            hide cat with moveoutbottom
    return

# 4. From the 25th, with 4 paw prints or more: the key
label maachan_key:
    naomi surprised "What have you got there?"
    show cat happy
    naomi thinking "(He drops it beside me.)"
    window hide
    call screen key_look(story=True)
    $ inventory.update({"key_front":["A key with a tag. It says 202."]})
    naomi surprised "A key?"
    naomi troubled "There's no room 202 here."
    show cat neutral
    cat "Meow."
    naomi thinking "(It's so new. Nothing here looks like it.)"
    naomi troubled "(So why does it feel like mine?)"
    $ write_note("kirako", "Maachan brought me a key. It says 202. None of the doors here have a number.")
    show cat happy
    cat "Meow."
    hide cat with moveoutbottom
    return

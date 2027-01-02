################################################################################
## Initialization
################################################################################

init offset = -1


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):
    style_prefix "say"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"

        # Skip button. It lines up with the start of the dialogue, away from the
        # right side of the screen where players tap to continue.
        if bottom_buttons:
            textbutton _("Skip") text_size 34 text_font gui.text_font text_selected_color "#990000" action Skip() xpos gui.dialogue_xpos yalign 1.0 yoffset -14
        else:
            # The "<" back button. Its background is the dialogue box's own
            # colour, filled in, so it's quiet but still easy to see.
            button:
                style "say_back_button"
                alt _("Back")
                add "gui/back_line.png" align (0.5, 0.5) alpha 0.75
                action back_action()

    ## If there's a side image, display it above the text. Do not display on the
    ## phone variant - there's no room.
    ## [Forced display of the side image] if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Back button: the curly red arrow. It goes back one line, or one step on screens
## with no dialogue. When there's a dialogue box, a small "<" in the box does the same
## (screen say). When there isn't, it's the last icon of the menu on the left (side_menu). If the day
## display is hidden, that menu is too, so the arrow sits top left instead:
##   use back_button                -> top left, only while the day display is hidden
##   use back_button(always=True)   -> top left, for screens that cover the day display
screen back_button(always=False):
    if not bottom_buttons and (always or not day_display or not menu_on_left):
        fixed:
            pos (14, 10) xysize (122, 112)
            use side_menu_item("images/menu/back.webp", _("Back"), back_action())

init python:
    def back_action():
        # On the very first line it does nothing, rather than letting the tap
        # through to the next line
        return Rollback() if renpy.can_rollback() else NullAction()

## Make the namebox available for styling through the Character object.
init python:
    config.character_id_prefixes.append('namebox')

style say_back_button is default:
    xpos gui.dialogue_xpos
    yalign 1.0 yoffset -34
    xysize (96, 64)
    padding (0, 0, 0, 0)
    background Solid("#d7ceb9")
    hover_background Solid("#e9e2d0")

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action

    # Choices with no line above them have no dialogue box with a "<"
    if not renpy.get_screen("say"):
        use back_button


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 1.0
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")
    # This sets the background of the choice button forcefully to this, but cancels out hover
    background "gui/button/choice_idle_background.png"

style choice_button_text is default:
    properties gui.button_text_properties("choice_button")

## Dev mode screen ###############################################################
## This screen is shown at the end of the day.

screen dev_overlay():
    if dev_overlay == True:
        frame:
            xalign 1.0 yalign 0.0
            xpadding 20
            ypadding 20
            vbox:
                spacing 6
                text "total days: [totaldays] days left"
                text "merchant pts: [relationship_points['merchant']]"
                text "merchant stage: [get_stage('merchant')]"
                text "café visits: [total_visits['merchant']]"
                text "visited today: [visited_today['merchant']]"
                text "encounters: [encounters['merchant']]"
                text "office visits: [location_visits['office']]"

init python:
    config.overlay_screens.append("dev_overlay")

default dev_overlay = False

## Bedroom screen ###############################################################
## This screen is shown at the end of the day.

## Name tags for things the player can tap. A tag disappears for good once the
## player has tapped that thing. Taps go through the tag to the button behind it.
##   use name_tag("Dresser", 1370, 640, "dresser")            -> pulses
##   use name_tag("Exit", 959, 620, "dept_exit", pulse=False) -> stays still

default explored = []

init python:
    def mark_explored(key):
        if key not in explored:
            explored.append(key)

transform tag_pulse:
    subpixel True
    zoom 1.0
    block:
        ease 0.6 zoom 1.12
        ease 0.6 zoom 1.0
        pause 0.4

transform tag_still:
    zoom 1.0

screen name_tag(label, x, y, key, pulse=True):
    if key not in explored:
        frame:
            at (tag_pulse if pulse else tag_still)
            xpos x ypos y xanchor 0.5 yanchor 0.5
            padding (3, 3, 3, 3)
            background "#3b2a1a"
            frame:
                padding (19, 6, 19, 6)
                background "#fbf3dc"
                text label size 36 font gui.text_font color "#3b2a1a"

screen bedroom():

    add "bg bedroom"
    
    imagebutton:
        xpos 1119 ypos 262
        idle im.Scale("images/bedroom/bedroom_dresser.webp",501,725)
        hover im.MatrixColor(im.Scale("images/bedroom/bedroom_dresser.webp",501,725),im.matrix.brightness(0.2))
        action [Function(mark_explored, "dresser"), Show("wardrobe")]

    imagebutton:
        xalign 0.0 yalign 1.0
        idle im.Scale("images/bedroom/bedroom_bed.webp",1200,494)
        hover im.MatrixColor(im.Scale("images/bedroom/bedroom_bed.webp",1200,494),im.matrix.brightness(0.2))
        # Only the bed itself can be tapped, not the empty corners of its picture
        focus_mask True
        action [Function(mark_explored, "bed"), Jump("end_day")]

    # Maachan, only on his own nights (script_05_kirako.rpy). His picture is as big as
    # the screen, so a new drawing goes wherever it's drawn. Only the cat can be tapped
    if maachan_tonight:
        imagebutton:
            idle "images/bedroom/bedroom_cat.webp"
            hover im.MatrixColor("images/bedroom/bedroom_cat.webp",im.matrix.brightness(0.2))
            focus_mask True
            action Jump("maachan_tapped")

    # The little red book by the flowers is Naomi's notebook. It can be opened
    # once she has written something. A "!" bounces on it when there is a new line.
    if notebook_pages():
        button:
            area (1600, 400, 220, 195)
            background None
            action [Function(mark_explored, "notebook"), Function(open_notebook), Show("notebook")]
        use name_tag(_("Notebook"), 1710, 435, "notebook", pulse=False)
        if notebook_any_new():
            use new_mark(1722, 515)

    # The calendar on the wall. She crosses off the day when she goes to bed.
    imagebutton:
        xpos 1566 ypos 245
        idle "images/bedroom/bedroom_calendar.webp"
        hover im.MatrixColor("images/bedroom/bedroom_calendar.webp",im.matrix.brightness(0.2))
        action [Function(mark_explored, "calendar"), SetVariable("calendar_new", False), Show("calendar")]
    use name_tag(_("Calendar"), 1624, 215, "calendar", pulse=False)
    # A "!" bounces on it when there is a new event
    if calendar_new:
        use new_mark(1680, 285, 44)

    use name_tag(_("Dresser"), 1370, 640, "dresser")
    # Beside Maachan when he's there
    use name_tag(_("Bed: end the day"), 300 if maachan_tonight else 560, 860, "bed", pulse=False)
    if maachan_tonight:
        use name_tag(cat_name, 800, 745, "maachan_%d" % kirako_story_step)

    use back_button

## The clock ###################################################################
## Jacq's clock in two pictures, so the arrow can move: the dial and the arrow
## (cut out of the old morning, afternoon and evening pictures). When half a day
## has passed, the arrow swings to the next part of the day.

define CLOCK_ANGLES = {2: -62, 1: 0, 0: 62}     # morning, afternoon, evening

# The part of the day the clock showed last. When it isn't timeslot, it swings.
default clock_last = 2

transform clock_turn(start, end):
    subpixel True
    transform_anchor True
    anchor (0.5, 0.5) pos (76, 85)
    rotate start
    pause 0.5
    ease 1.2 rotate end

# The same, again and again, to show how much time something takes
transform clock_turn_loop(start, end):
    subpixel True
    transform_anchor True
    anchor (0.5, 0.5) pos (76, 85)
    rotate start
    block:
        pause 0.5
        ease 1.2 rotate end
        pause 1.2
        ease 0.4 rotate start
        repeat

screen clock_face(start, end, loop=False):
    add "images/menu/clock_dial.webp"
    if loop:
        add "images/menu/clock_arrow.webp" at clock_turn_loop(CLOCK_ANGLES.get(start, 0), CLOCK_ANGLES.get(end, 0))
    else:
        add "images/menu/clock_arrow.webp" at clock_turn(CLOCK_ANGLES.get(start, 0), CLOCK_ANGLES.get(end, 0))

screen day_clock():
    use clock_face(clock_last, timeslot)
    if clock_last != timeslot:
        timer 2.0 action SetVariable("clock_last", timeslot)

## Long presses ################################################################
## Letting go after holding the screen used to go to the next line, like a tap.
## This ignores it. Buttons, dragging and scrolling still work with a long press.

init python:

    LONG_PRESS = 0.5    # seconds

    class IgnoreLongPress(renpy.Displayable):

        def __init__(self, **kwargs):
            super(IgnoreLongPress, self).__init__(**kwargs)
            self.pressed = None

        def render(self, width, height, st, at):
            return renpy.Render(0, 0)

        def event(self, ev, x, y, st):
            import pygame, time
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                self.pressed = time.time()
            elif ev.type == pygame.MOUSEBUTTONUP and ev.button == 1:
                pressed, self.pressed = self.pressed, None
                if pressed is None or time.time() - pressed < LONG_PRESS:
                    return
                if renpy.display.focus.get_grab():
                    return
                if isinstance(renpy.display.focus.get_focused(), renpy.display.behavior.Button):
                    return
                raise renpy.IgnoreEvent()

    ignore_long_press = IgnoreLongPress()
    config.overlay_screens.append("long_press_guard")

screen long_press_guard():
    zorder 200
    add ignore_long_press

## DayDisplay screen ###############################################################
## This screen is used to show the time of the day

screen DayDisplay():
    ## Ensure this appears on top of other screens.
    zorder 1

    if day_display == True:

        # if timeslot == 2:
        #     python: 
        #         timeofday = "Morning"
        # elif timeslot == 1:
        #     python:
        #         timeofday = "Afternoon"
        # elif timeslot == 0:
        #     python:
        #         timeofday = "Evening"
        # else:
        #     python:
        #         timeofday = "Error"
    
        # Set day of week
        if dayofweeknumber == 1:
            python:
                dayofweek = "Monday"
        elif dayofweeknumber == 2:
            python:
                dayofweek = "Tuesday"
        elif dayofweeknumber == 3:
            python:
                dayofweek = "Wednesday"
        elif dayofweeknumber == 4:
            python:
                dayofweek = "Thursday"
        elif dayofweeknumber == 5:
            python:
                dayofweek = "Friday"
        elif dayofweeknumber == 6:
            python:
                dayofweek = "Saturday"
        elif dayofweeknumber == 7:
            python:
                dayofweek = "Sunday"
        else:
            python:
                dayofweek = "Error"

        image "images/dept/counter_money.webp" zoom 0.5 ypos 0 xpos 0.07 alpha 0.6
        #Set timeofday icon
        fixed:
            pos (38, 21) xysize (149, 104)
            use day_clock
        text "[dayofweek]" ypos 0.05 xpos 0.1 at transform:
            alpha 0.0
            pause 3.0
            alpha 1.0
        #image "images/dept/counter_money.webp" zoom 0.5 ypos 0 xpos 0.27 alpha 0.6
        #text "[totaldays] days left" ypos 0.05 xpos 0.3
        text "[totaldays] days left" ypos 0.05 xpos 0.1 at transform:
            alpha 1.0
            pause 3.0
            alpha 0.0
        image "images/dept/counter_money.webp" zoom 0.5 xsize 600 ypos 0 xpos 0.83 alpha 0.6
        hbox:
            xalign 0.95 ypos 0.05
            text "¥[money]"
        if menu_on_left:
            use side_menu
        else:
            use menu_button
        # imagebutton:
        #     ypos 0.03 xpos 0.6
        #     idle im.Scale("images/menu/inventory.webp",80,80)
        #     hover im.MatrixColor(im.Scale("images/menu/inventory.webp",80,80),im.matrix.brightness(0.2))
        #     action Show("inventory")
        # imagebutton:
        #     ypos 0.03 xpos 0.66
        #     idle im.Scale("images/menu/clothes.webp",80,80)
        #     hover im.MatrixColor(im.Scale("images/menu/clothes.webp",80,80),im.matrix.brightness(0.2))
        #     action Show("wardrobe")
        # imagebutton:
        #     ypos 0.03 xpos 0.72
        #     idle im.Scale("images/menu/save.webp",80,80)
        #     hover im.MatrixColor(im.Scale("images/menu/save.webp",80,80),im.matrix.brightness(0.2))
        #     action ShowMenu("save")
        # imagebutton:
        #     ypos 0.03 xpos 0.78
        #     idle im.Scale("images/menu/settings.webp",80,80)
        #     hover im.MatrixColor(im.Scale("images/menu/settings.webp",80,80),im.matrix.brightness(0.2))
        #     action ShowMenu("preferences")

        # ## Merchant stats for testing
        # text "Encounter: [encounters["merchant"]]" ypos 0.4 xpos 0.05
        # textbutton "+":
        #     ypos 0.4
        #     xpos 0.2
        #     action IncrementVariable("encounters["merchant"]")
        # textbutton "reset":
        #     ypos 0.4
        #     xpos 0.23
        #     action SetVariable("encounters["merchant"]",0)  
        # text "Job: [merchant_job]" ypos 0.45 xpos 0.05
        # textbutton "+":
        #     ypos 0.45
        #     xpos 0.2
        #     action IncrementVariable("merchant_job")
        # textbutton "reset":
        #     ypos 0.45
        #     xpos 0.23
        #     action SetVariable("merchnt_job",0) 
        # text "Affection: [merchant_affection]" ypos 0.5 xpos 0.05
        # textbutton "+":
        #     ypos 0.5
        #     xpos 0.2
        #     action IncrementVariable("merchant_affection")
        # textbutton "reset":
        #     ypos 0.5
        #     xpos 0.23
        #     action SetVariable("merchant_affection",0)

## This code ensures that the daydisplay screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("DayDisplay")

default day_display = True

## TRIAL: the menu stacked on the left, above Naomi's head, always on screen.
## To go back to the "<" button on the money bar, change True to False.
define menu_on_left = True

## The red "!" on Bag and Clothes. It shows when something has been added since the
## player last opened that screen, and goes away when they open it.
default bag_seen = []
default wardrobe_seen = ["dress_waitress", "shoes_geta"]    # what Naomi starts with

init python:
    def wardrobe_items():
        return (wardrobe_dress + wardrobe_shoes + list(wardrobe_hair) + wardrobe_accessories
            + wardrobe_parasol + wardrobe_eye + wardrobe_cheek + wardrobe_lip)

    def new_in_bag():
        return any(item not in bag_seen for item in inventory)

    def new_in_wardrobe():
        return any(item not in wardrobe_seen for item in wardrobe_items())

    def mark_bag_seen():
        store.bag_seen = list(inventory)

    def mark_wardrobe_seen():
        store.wardrobe_seen = wardrobe_items()

## The four items and the back arrow, shown by DayDisplay. They hide whenever the day display hides.
screen side_menu():
    vbox:
        xpos 14 ypos 128
        spacing 6
        use side_menu_item("images/menu/inventory.webp", _("Bag"), Show("inventory"), new_in_bag())
        use side_menu_item("images/menu/clothes.webp", _("Clothes"), Show("wardrobe"), new_in_wardrobe())
        use side_menu_item("images/menu/save.webp", _("Save"), ShowMenu("save"))
        use side_menu_item("images/menu/settings.webp", _("Settings"), ShowMenu("preferences"))
        # While there's a dialogue box, the "<" in there does this instead
        if not bottom_buttons and not renpy.get_screen("say"):
            use side_menu_item("images/menu/back.webp", _("Back"), back_action())

## One icon, with some empty space around it that can be tapped too.
## Its name isn't shown, only read aloud by self-voicing.
screen side_menu_item(icon, label, act, new=False):
    button:
        xysize (122, 112)
        padding (0, 0, 0, 0)
        background Transform(im.Scale(icon, 94, 94), align=(0.5, 0.5))
        hover_background Transform(im.MatrixColor(im.Scale(icon, 94, 94), im.matrix.brightness(0.2)), align=(0.5, 0.5))
        action act
        alt label
        if new:
            fixed:
                use new_mark(100, 31, 48)

## The button that opens the menu. Used by DayDisplay. Its "Menu" name tag
## disappears for good after the first tap, like the tags on the other screens.
screen menu_button():
    use menu_tab("images/menu/menu_open.webp", [Function(mark_explored, "menu"), Show("ExpandMenu")])
    if new_in_bag() or new_in_wardrobe():
        use new_mark(1637, 45, 48)

    if "menu" not in explored:
        # Lets the player tap the name tag as well as the button
        button:
            area (1390, 32, 165, 90)
            background None
            action [Function(mark_explored, "menu"), Show("ExpandMenu")]
        use name_tag(_("Menu"), 1467, 77, "menu")

## The tab on the money bar
screen menu_tab(icon, act):
    button:
        xpos 1555 ypos 32
        xysize (90, 90)
        padding (0, 0, 0, 0)
        background None
        action act
        add im.Scale(icon, 90, 90) alpha 0.8

## One icon with its name underneath
screen menu_icon(icon, label, act, new=False):
    button:
        xysize (130, 150)
        padding (0, 0, 0, 0)
        background None
        action act
        add im.Scale(icon, 100, 100) xalign 0.5 yalign 0.0
        if new:
            use new_mark(110, 20, 48)
        text label:
            xalign 0.5 yalign 1.0
            size 30 font gui.text_font
            color "#3b2a1a" hover_color "#990000"
            outlines [(3, "#ffffff", 0, 0)]

## Stays open until the player picks something, presses the tab or taps elsewhere.
screen ExpandMenu():
    zorder 2
    dismiss action Hide("ExpandMenu")

    use menu_tab("images/menu/menu_close.webp", Hide("ExpandMenu"))

    fixed at expand_menu:
        xpos 965 ypos 10
        xysize (580, 150)
        hbox:
            spacing 20
            use menu_icon("images/menu/inventory.webp", _("Bag"), [Hide("ExpandMenu"), Show("inventory")], new_in_bag())
            use menu_icon("images/menu/clothes.webp", _("Clothes"), [Hide("ExpandMenu"), Show("wardrobe")], new_in_wardrobe())
            use menu_icon("images/menu/save.webp", _("Save"), [Hide("ExpandMenu"), ShowMenu("save")])
            use menu_icon("images/menu/settings.webp", _("Settings"), [Hide("ExpandMenu"), ShowMenu("preferences")])


transform expand_menu:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .25 alpha 0.0

## GuyDisplay screen ###############################################################
## This screen is used to show the progression of stats, for debugging

screen GuyDisplay():
    ## Ensure this appears on top of other screens.
    zorder 99

    # if guy_display == True:
        # text "Strength: [strength]" ypos 0.2 xpos 0.7
        # text "Charisma: [charisma]" ypos 0.25 xpos 0.7
        # text "Musician Encounter: [encounters["musician"]]" ypos 0.2 xpos 0.7
        # text "Musician Affection: [musician_affection]" ypos 0.25 xpos 0.7
        # text "Merchant Encounter: [encounters["merchant"]]" ypos 0.3 xpos 0.7
        # text "Merchant Affection: [merchant_affection]" ypos 0.35 xpos 0.7
        # text "Fighter Encounter: [encounters["fighter"]]" ypos 0.4 xpos 0.7
        # text "Fighter Affection: [fighter_affection]" ypos 0.45 xpos 0.7

## This code ensures that the daydisplay screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("GuyDisplay")

default guy_display = False

## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu and bottom_buttons:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Back") action Rollback()
            textbutton _("History") action ShowMenu('history')
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Save") action ShowMenu('save')
            textbutton _("Q.Save") action QuickSave()
            textbutton _("Q.Load") action QuickLoad()
            textbutton _("Prefs") action ShowMenu('preferences')


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

## The buttons at the bottom of the screen: the quick menu above and the "Skip"
## button in the text box. To bring them back, change False to True. While
## they are hidden, the text box has a small "<" instead, and the red back arrow shows elsewhere.
define bottom_buttons = False

style quick_button is default
style quick_button_text is button_text

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.button_text_properties("quick_button")


################################################################################
## Main and Game Menu Screens
################################################################################

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("Start") action Start()

        else:

            textbutton _("History") action ShowMenu("history")

            textbutton _("Save") action ShowMenu("save")

        textbutton _("Load") action ShowMenu("load")

        textbutton _("Preferences") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("End Replay") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("Main Menu") action MainMenu()

        textbutton _("About") action ShowMenu("about")

        textbutton _("Gallery") action ShowMenu("gallery")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## Help isn't necessary or relevant to mobile devices.
            textbutton _("Help") action ShowMenu("help")

        if renpy.variant("pc"):

            ## The quit button is banned on iOS and unnecessary on Android and
            ## Web.
            textbutton _("Quit") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.button_text_properties("navigation_button")


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu

    add gui.main_menu_background

    ## This empty frame darkens the main menu.
    frame:
        style "main_menu_frame"

    ## The use statement includes another screen inside this one. The actual
    ## contents of the main menu are in the navigation screen.
    use navigation

    if gui.show_name:

        vbox:
            style "main_menu_vbox"

            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version]":
                style "main_menu_version"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the background, title, and navigation.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid".
## This screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.

screen game_menu(title, scroll=None, yinitial=0.0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Reserve space for the navigation section.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("Return"):
        style "return_button"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size gui.title_text_size
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## Gallery screen ##############################################################
##
## This screen is for the user to view the cutscenes that have been unlocked in the game.


init python:
    gallery = Gallery()

    gallery.button("merchant_1")
    gallery.image("merchant_cutscene_1")
    gallery.condition("persistent.merchant_cutscene_1_unlocked")
    gallery.button("merchant_2")
    gallery.image("merchant_cutscene_2")
    gallery.condition("persistent.merchant_cutscene_2_unlocked")
    gallery.button("musician_1")
    gallery.image("musician_cutscene_11")
    gallery.image("musician_cutscene_12")
    gallery.button("musician_2")
    gallery.image("musician_cutscene_2")

    characters = {
        "musician": {
            "name": "Saito Hideo",
            "bio": "He’s shy and comes off as aloof, but his gentle nature is evident in his kind words and delicate sensibility for music.",
            "bio2": "When playing, he reveals a different side to him.",
            "bio2_width": 460,
            "favorite": "Pudding",
            "occupation": "Musician",
            "height": "178 cm",
            "quote": "\"...It's fine. The pudding's the same either way.\"",
            "image": "images/musician/musician thinking.webp",
            "cutscenes": ["musician_1", "musician_2"],
            "cutscene_previews": [
                "images/musician/musician_cutscene_11.webp",
                "images/musician/musician_cutscene_2.webp",
            ],
        },
        "merchant": {
            "name": "Fujiya Yujiro",
            "bio": "Due to his father’s stern upbringing as heir, he appears cold and overbearing.",
            "bio2": "A kind heart who cares deeply about people.",
            "bio2_width": 400,
            "favorite": "Steak",
            "occupation": "Merchant",
            "height": "182 cm",
            "quote": "\"You'll earn more working for me. I'll be expecting you.\"",
            "image": "images/merchant/merchant happy.webp",
            "cutscenes": ["merchant_1", "merchant_2"],
            "cutscene_previews": [
                "images/merchant/merchant_cutscene_1.webp",
                "images/merchant/merchant_cutscene_2.webp",
            ],
        },
    }

default current_char = "musician"

## ATL for button slide
transform hover_slide:
    zoom 0.5
    # Default state
    on idle:
        ease 0.2 xoffset 0 yoffset 0
    # What happens when the mouse enters the button
    on hover:
        ease 0.2 xoffset 15 # Moves 15px right and 5px up

screen gallery():

    tag menu

    python:
        c = characters[current_char]

    # Render background
    image "gui/gallery/gallery_bg.webp"
    
    # Bio text
    vbox:
        xalign 0.2
        yalign 0.65
        spacing 40
        xmaximum 520

        vbox:
            spacing 20
            box_wrap True

            text c["bio"] size 42
            text c["bio2"] size 42 xmaximum c["bio2_width"]

        hbox:
            spacing 20
            box_wrap True
            xmaximum 300

            text "Favorite food:" size 42
            text c["favorite"] size 42

        hbox:
            spacing 20
            box_wrap True
            xmaximum 150

            text "Occupation:" size 42
            text c["occupation"] size 42

        hbox:
            spacing 20
            box_wrap True
            xmaximum 150

            text "Height:" size 42
            text c["height"] size 42

    # Render guy
    image c["image"] at transform:
        xalign 0.5 yalign 0.2 zoom 0.6

    # Name box
    image "gui/gallery/gallery_name.webp" at transform:
        zoom 0.5 xalign 0.5 yalign 0.95
    text c["name"] xalign 0.5 yalign 0.9 size 100 font "Staatliches-Regular.ttf"

    # Quote box
    image "gui/gallery/gallery_quote.webp" at transform:
        zoom 0.5 xalign 1.0 yalign 0.0
    hbox:
        xalign 0.9
        yalign 0.15
        box_wrap True
        xmaximum 400
        text c["quote"] textalign 0.5 yalign 0.5 size 50

    # Cutscene frames
    image "gui/gallery/cutscene_frame.webp" at transform:
        zoom 0.5 xalign 1.0 yalign 1.0

    # Cutscenes
    vbox:
        xalign 0.96
        yalign 0.9
        spacing 50

        # add gallery.make_button(name="musician_1",unlocked=im.FactorScale("images/musician/musician_cutscene_11.webp",0.12,0.12),locked="images/locked.webp")
        # add gallery.make_button(name="musician_2",unlocked=im.FactorScale("images/musician/musician_cutscene_2.webp",0.12,0.12),locked="images/locked.webp")

        for i, btn_name in enumerate(c["cutscenes"]):
            add gallery.make_button(
                name=btn_name,
                unlocked=im.FactorScale(c["cutscene_previews"][i], 0.24, 0.24),
                locked="images/locked.webp"
            )
    
    ## Side tabs
    vbox:
        xpos -0.02
        yalign 0.8
        spacing 10
    
        imagebutton:
            idle "gui/gallery/gallery_tab_merchant.webp"
            hover "gui/gallery/gallery_tab_merchant.webp"
            action [SetVariable("current_char", "merchant"), ShowTransient("gallery")]
            at hover_slide
        imagebutton:
            idle "gui/gallery/gallery_tab_fighter.webp"
            hover "gui/gallery/gallery_tab_fighter.webp"
            action Return()
            at hover_slide
        imagebutton:
            idle "gui/gallery/gallery_tab_soldier.webp"
            hover "gui/gallery/gallery_tab_soldier.webp"
            action Return()
            at hover_slide
        imagebutton:
            idle "gui/gallery/gallery_tab_doctor.webp"
            hover "gui/gallery/gallery_tab_doctor.webp"
            action Return()
            at hover_slide
        imagebutton:
            idle "gui/gallery/gallery_tab_musician.webp"
            hover "gui/gallery/gallery_tab_musician.webp"
            action [SetVariable("current_char", "musician"), ShowTransient("gallery")]
            at hover_slide

    ## Button to go back to main menu
    imagebutton:
        xalign 0 yalign 0
        idle im.FactorScale("images/back.webp",0.5,0.5)
        hover im.FactorScale(im.MatrixColor("images/back.webp",im.matrix.brightness(0.2)),0.5,0.5)
        action Return()

## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

screen about():

    tag menu

    ## This use statement includes the game_menu screen inside this one. The
    ## vbox child is then included inside the viewport inside the game_menu
    ## screen.
    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Version [config.version!t]\n")

            ## gui.about is usually set in options.rpy.
            if gui.about:
                text "[gui.about!t]\n"

            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## Load and Save screens #######################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Save"))


screen load():

    tag menu

    use file_slots(_("Load"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use game_menu(title):

        fixed:

            ## This ensures the input will get the enter event before any of the
            ## buttons do.
            order_reverse True

            ## The page name, which can be edited by clicking on a button.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## The grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5

                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Q") action FilePage("quick")

                    ## range(1, 10) gives the numbers from 1 to 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Upload Sync"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Download Sync"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.button_text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.button_text_properties("slot_button")


## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Preferences"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Display")
                        textbutton _("Window") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                ## Additional vboxes of type "radio_pref" or "check_pref" can be
                ## added here, to add additional creator-defined preferences.

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Text Speed")

                    bar value Preference("text speed")

                    label _("Auto-Forward Time")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Music Volume")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Sound Volume")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Voice Volume")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Mute All"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.button_text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.button_text_properties("check_button")

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.button_text_properties("slider_button")

style slider_vbox:
    xsize 675


## History screen ##############################################################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False

    use game_menu(_("History"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0):

        style_prefix "history"

        for h in _history_list:

            window:

                ## This lays things out properly if history_height is None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Take the color of the who text from the Character, if
                        ## set.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("The dialogue history is empty.")


## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Help screen #################################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("Keyboard") action SetScreenVariable("device", "keyboard")
                textbutton _("Mouse") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Escape")
        text _("Accesses the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

    hbox:
        label "Shift+A"
        text _("Opens the accessibility menu.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

    hbox:
        label _("Mouse Wheel Up\nClick Rollback Side")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")


    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide")
        text _("Accesses the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.button_text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Yes") action yes_action
                textbutton _("No") action no_action

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/textbox.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.button_text_properties("confirm_button")


## Skip indicator screen #######################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

init python:

    def skip_is_on():
        return bool(config.skipping)

    def end_skip():
        config.skipping = None
        renpy.restart_interaction()

# Shows at the top of the screen while skipping. Tapping it stops the skip.
screen skip_indicator():

    zorder 100

    if skip_is_on():
        button:
            xalign 0.5 ypos 24
            padding (3, 3, 3, 3)
            background "#fbf3dc"
            action Function(end_skip)

            frame:
                padding (28, 12, 28, 12)
                background "#990000"

                hbox:
                    spacing 6

                    text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle" yalign 0.5
                    text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle" yalign 0.5
                    text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle" yalign 0.5
                    null width 8
                    text _("Skipping. Tap to stop") size 36 font gui.text_font color "#fbf3dc" yalign 0.5


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    xalign gui.skip_xalign
    yalign gui.skip_yalign
    background Null()
    # background Frame("images/dept/counter_money.webp", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"
    color "#fbf3dc"
    size 36


## Notify screen ###############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is quicksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    dismiss action Hide("notify")

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    #timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    xalign gui.notify_xalign
    ypos gui.notify_ypos

    background Frame("gui/textbox.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## NVL screen ##################################################################
##
## This screen is used for NVL-mode dialogue and menus.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Displays dialogue in either a vpgrid or the vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Displays the menu, if given. The menu may be displayed incorrectly if
        ## config.narrator_menu is set to True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## This controls the maximum number of NVL-mode entries that can be displayed at
## once.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.button_text_properties("nvl_button")


## Bubble screen ###############################################################
##
## The bubble screen is used to display dialogue to the player when using speech
## bubbles. The bubble screen takes the same parameters as the say screen, must
## create a displayable with the id of "what", and can create displayables with
## the "namebox", "who", and "window" ids.
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Mobile Variants
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## Since a mouse may not be present, we replace the quick menu with a version
## that uses fewer and bigger buttons that are easier to touch.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu and bottom_buttons:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Back") action Rollback()
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900

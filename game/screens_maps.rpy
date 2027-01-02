## Imagemap screen ###############################################################
##
## This screen is used to display the in-game choices in an image map.

## Shared map pieces ###########################################################

# Turns True the first time the player opens the Ginza map
default ginza_visited = False

# Places that have opened but the player hasn't visited yet.
# They get the "New" tag (gui/map/new_tag.webp) on the map.
default new_places = []

# Which map each place is on, so the right sign gets the tag
define GINZA_PLACES = ["dept", "theatre", "office", "hospital"]
define ASAKUSA_PLACES = ["shrine", "cafe"]

init python:

    def open_place(key, name):
        # Tag a place as new and tell the player. Call at the end of the scene.
        if key not in new_places:
            new_places.append(key)
        renpy.show_screen("place_notice", [name])

    def tag_starting_places():
        # When Kirako gives Naomi the map: the places open from the start
        for key in ["dept", "shrine"]:
            if key not in new_places:
                new_places.append(key)
        renpy.show_screen("place_notice", ["Asakusa Shrine", "Department Store"])

    def announce_recipe():
        # Call when the story opens "Try new recipe", after the dish's flag is set
        renpy.show_screen("place_notice", ["Cafe Diamond"], title="New recipe to try")

    def has_tag(key):
        # The cafe is tagged while "Try new recipe" is open, so its tag stays
        # until the dish is made. Other places are tagged until they're visited.
        if key == "cafe":
            return kitchen_open()
        return key in new_places

    def any_new(places):
        # True if any place in the list still has its tag
        return any(has_tag(key) for key in places)

    def visit_place(key):
        # Remove the tag. Call at the start of the place's label.
        if key in new_places:
            new_places.remove(key)

# The small card that announces a new place. It sits on the left, under the
# day display, so it stays clear of the characters. It doesn't stop the story,
# and it fades by itself.
transform notice_slide:
    on show:
        alpha 0.0 xoffset -60
        easeout 0.4 alpha 1.0 xoffset 0
    on hide:
        linear 0.4 alpha 0.0

# names is a list, so one card can announce several places.
# title replaces the usual first line, e.g. for a new recipe.
screen place_notice(names, title=None):
    zorder 3

    frame at notice_slide:
        xpos 38 ypos 140
        xysize (470, 70 + 40 * len(names))
        padding (3, 3, 3, 3)
        background "#3b2a1a"

        add Solid("#fbf3dc")
        add im.Scale("gui/map/new_tag.webp", 80, 80) xpos 12 yalign 0.5
        vbox:
            xpos 107 yalign 0.5
            spacing 4
            text (title or (_("New place on your map") if len(names) == 1 else _("New places on your map"))) size 26 font gui.text_font color "#3b2a1a"
            for name in names:
                text name size 28 font gui.text_font color "#990000"

    timer 6.0 action Hide("place_notice")

# The "New" tag on a building
transform new_bounce:
    subpixel True
    yoffset 0
    block:
        ease 0.5 yoffset -12
        ease 0.5 yoffset 0
        pause 0.3

screen new_tag(key, x, y, size=90):
    if has_tag(key):
        add im.Scale("gui/map/new_tag.webp", size, size) at new_bounce:
            xpos x ypos y

# Gentle pulse for the Ginza sign until the player has been there,
# and again whenever something new opens in Ginza
transform sign_pulse:
    subpixel True
    zoom 1.0
    block:
        ease 0.6 zoom 1.12
        ease 0.6 zoom 1.0
        pause 0.4

transform sign_still:
    zoom 1.0

# The sign on the map edge that leads to the other map.
# act: what it does, if it shouldn't go to target.
#   use map_sign("ginza", "To\nCentral\nTokyo", "ginza_small", 0.0, 59)
# side: 0.0 = left edge, 1.0 = right edge. label_x: middle of the sign's plate.
screen map_sign(place, label, target, side, label_x, pulse=False, new=False, act=None):
    button:
        at (sign_pulse if pulse else sign_still)
        xalign side yalign 0.5
        xysize (140, 329)
        padding (0, 0, 0, 0)
        background im.Scale("gui/map/arrow_" + place + "_hover.webp", 140, 329)
        hover_background im.MatrixColor(im.Scale("gui/map/arrow_" + place + "_hover.webp", 140, 329), im.matrix.brightness(-0.12))
        action (act or Jump(target))
        if new:
            add im.Scale("gui/map/new_tag.webp", 80, 80) xpos label_x xanchor 0.5 ypos 44
        text label:
            xpos label_x xanchor 0.5 ypos 196
            textalign 0.5 size 26 line_spacing -4
            font gui.text_font color "#3b2a1a"

# The card that opens when a place on the map is tapped, so nobody goes there by
# accident. Going somewhere always uses half a day, and the clock shows it.
#   action Show("place_card", None, _("Department Store"), "dept_store")
screen place_card(name, target):
    zorder 4
    modal True

    # Tapping anywhere else is the same as "Not now"
    button:
        xysize (1920, 1080)
        background Solid("#1a100a66")
        action Hide("place_card")

    frame:
        align (0.5, 0.5)
        xysize (860, 400)
        padding (3, 3, 3, 3)
        background "#3b2a1a"
        modal True

        add Solid("#fbf3dc")

        fixed:
            pos (60, 62) xysize (149, 104)
            use clock_face(timeslot, max(timeslot - 1, 0), True)

        vbox:
            xpos 250 ypos 48
            spacing 14
            text name size 54 font gui.text_font color "#990000"
            text (_("This will take the whole morning.") if timeslot == 2 else _("This will take the whole afternoon.")):
                size 34 font gui.text_font color "#3b2a1a"

        hbox:
            style_prefix "kitchen"
            xalign 0.5 ypos 250
            spacing 40
            textbutton _("Not now") action Hide("place_card") xminimum 300
            textbutton _("Go") action [Hide("place_card"), Jump(target)] xminimum 300

# An invisible button over a place that isn't open yet
screen locked_place(x, y, w, h):
    button:
        area (x, y, w, h)
        background None
        action Show("map_thought")

# Naomi's thought when a locked place is tapped. Tap anywhere to close.
screen map_thought(line="(I have no reason to go there yet.)"):
    zorder 3
    modal True
    dismiss action Hide("map_thought")

    use thought_box(line)

# Naomi's words in the usual dialogue box, for screens that aren't part of the story
screen thought_box(line):
    window:
        style "window"
        window:
            style "namebox"
            text "Naomi" style "say_label" color "#702b00"
        text line style "say_dialogue"
        add "side naomi thinking" xalign 0.0 yalign 1.0

# The clock on the maps, beside the title
screen map_clock():
    fixed:
        pos (490, 18) xysize (149, 104)
        use day_clock

# The map in Naomi's bag. It's only for looking: nothing on it can be tapped
# except the sign to the other map. Naomi says so first, then a tap closes it.
screen bag_map():
    modal True
    zorder 6

    default place = "asakusa"
    default talking = True

    add im.Scale("gui/map/" + place + ("_ground_jp" if jp_lang else "_ground") + ".webp", 1920, 1080)
    add im.Scale("gui/map/" + place + ("_frame_jp" if jp_lang else "_frame") + ".webp", 1920, 1080)

    button:
        xysize (1920, 1080)
        background None
        action (SetScreenVariable("talking", False) if talking else Hide("bag_map"))

    if talking:
        use thought_box(_("(I'm just having a look. To go somewhere, I'll choose \"Go out\" in the morning or afternoon.)"))
    else:
        if place == "asakusa":
            use map_sign("ginza", "To\nCentral\nTokyo", None, 0.0, 59, act=SetScreenVariable("place", "ginza"))
        else:
            use map_sign("asakusa", "To\nAsakusa", None, 1.0, 81, act=SetScreenVariable("place", "asakusa"))

screen ginza_large():
    # modal True

    # Toggle the day_display off
    on "show" action SetVariable("day_display", False)
    on "hide" action SetVariable("day_display", True)

    viewport:
        draggable True
        
        fixed:
            xysize (3840, 2160)

            if jp_lang == True:
                add "gui/map/ginza_ground_jp.webp"
            else:
                add "gui/map/ginza_ground.webp"

            # Each place is a small picture on top of the map, which takes far less
            # memory than loading the whole map again for idle and hover
            imagebutton:
                pos (1573, 1069)
                idle "gui/map/ginza_dept_idle.webp"
                hover "gui/map/ginza_dept_hover.webp"
                action Show("place_card", None, _("Department Store"), "dept_store")
            if unlock_imp_th == True and dayofweeknumber < 6:
                imagebutton:
                    pos (149, 206)
                    idle "gui/map/ginza_theatre_idle.webp"
                    hover "gui/map/ginza_theatre_hover.webp"
                    action Show("place_card", None, _("Imperial Theatre"), "imperial_theatre")
            if unlock_off_bldg == True and dayofweeknumber < 6:
                imagebutton:
                    pos (3033, 1220)
                    idle "gui/map/ginza_office_idle.webp"
                    hover "gui/map/ginza_office_hover.webp"
                    action Show("place_card", None, _("Office"), "office_bldg")
            if unlock_hosp == True and dayofweeknumber < 6:
                imagebutton:
                    pos (2130, 1791)
                    idle "gui/map/ginza_hospital_idle.webp"
                    hover "gui/map/ginza_hospital_hover.webp"
                    action Show("place_card", None, _("Hospital"), "hospital")
            #hotspot (2553, 98, 1219, 556) action Jump("tokyo_station")

            # Places that are not open yet: Naomi says so instead of nothing happening
            if not (unlock_imp_th == True and dayofweeknumber < 6):
                use locked_place(149, 206, 709, 465)
            if not (unlock_off_bldg == True and dayofweeknumber < 6):
                use locked_place(3033, 1220, 554, 240)
            if not (unlock_hosp == True and dayofweeknumber < 6):
                use locked_place(2130, 1791, 853, 282)
            use locked_place(2553, 98, 1219, 556)

            # "New" tags
            use new_tag("dept", 2070, 950, 180)
            use new_tag("theatre", 700, 160, 180)
            use new_tag("office", 2960, 1140, 180)
            use new_tag("hospital", 2540, 1720, 180)

    # Set the frame
    if jp_lang == True:
        image im.Scale("gui/map/ginza_frame_jp.webp", 1920, 1080)
    else:
        image im.Scale("gui/map/ginza_frame.webp", 1920, 1080)  

    use map_clock

    # Button to navigate to Asakusa map
    use map_sign("asakusa", "To\nAsakusa", "asakusa_large", 1.0, 81, pulse=any_new(ASAKUSA_PLACES), new=any_new(ASAKUSA_PLACES))

    # Button to zoom out
    vbox:
        xalign 1.0
        yalign 1.0
        imagebutton:
            idle im.Scale("gui/zoomout_idle.png", 200, 200)
            hover im.Scale("gui/zoomout_hover.png", 200, 200)
            action Jump("ginza_small")

    use back_button(always=True)

screen ginza_small():
    # modal True

    # Toggle the day_display off
    on "show" action SetVariable("day_display", False)
    on "hide" action SetVariable("day_display", True)

    imagemap:
        idle im.Scale("gui/map/ginza_idle.webp", 1920, 1080)
        hover im.Scale("gui/map/ginza_hover.webp", 1920, 1080)
        if jp_lang == True:
            ground im.Scale("gui/map/ginza_ground_jp.webp",1920,1080)
        else:
            ground im.Scale("gui/map/ginza_ground.webp", 1920, 1080)
            
        hotspot (784, 539, 342, 324) action Show("place_card", None, _("Department Store"), "dept_store")
        if unlock_imp_th == True and dayofweeknumber < 6:
            hotspot (81, 104, 347, 237) action Show("place_card", None, _("Imperial Theatre"), "imperial_theatre")
        if unlock_off_bldg == True and dayofweeknumber < 6:
            hotspot (1521, 611, 277, 114) action Show("place_card", None, _("Office"), "office_bldg")
        if unlock_hosp == True and dayofweeknumber < 6:
            hotspot (1063, 898, 428, 136) action Show("place_card", None, _("Hospital"), "hospital")
        #hotspot (1266, 61, 613, 260) action Jump("tokyo_station")

    # Places that are not open yet: Naomi says so instead of nothing happening
    if not (unlock_imp_th == True and dayofweeknumber < 6):
        use locked_place(81, 104, 347, 237)
    if not (unlock_off_bldg == True and dayofweeknumber < 6):
        use locked_place(1521, 611, 277, 114)
    if not (unlock_hosp == True and dayofweeknumber < 6):
        use locked_place(1063, 898, 428, 136)
    use locked_place(1266, 61, 613, 260)

    # Set the frame
    if jp_lang == True:
        image im.Scale("gui/map/ginza_frame_jp.webp",1920,1080)
    else:
        image im.Scale("gui/map/ginza_frame.webp", 1920, 1080)

    # "New" tags
    use new_tag("dept", 1035, 475)
    use new_tag("theatre", 350, 80)
    use new_tag("office", 1480, 570)
    use new_tag("hospital", 1270, 860)

    use map_clock

    # Button to navigate to Asakusa map
    use map_sign("asakusa", "To\nAsakusa", "asakusa_small", 1.0, 81, pulse=any_new(ASAKUSA_PLACES), new=any_new(ASAKUSA_PLACES))
    
    # Button to zoom in
    vbox:
        xalign 1.0
        yalign 1.0
        imagebutton:
            idle im.Scale("gui/zoomin_idle.png", 200, 200)
            hover im.Scale("gui/zoomin_hover.png", 200, 200)
            action Jump("ginza_large")

    use back_button(always=True)

screen asakusa_large():

    # Toggle the day_display off
    on "show" action SetVariable("day_display", False)
    on "hide" action SetVariable("day_display", True)

    # modal True
    viewport:
        draggable True
        
        fixed:
            xysize (3840, 2160)

            if jp_lang == True:
                add "gui/map/asakusa_ground_jp.webp"
            else:
                add "gui/map/asakusa_ground.webp"

            # Each place is a small picture on top of the map, which takes far less
            # memory than loading the whole map again for idle and hover
            imagebutton:
                pos (1360, 1584)
                idle "gui/map/asakusa_cafe_idle.webp"
                hover "gui/map/asakusa_cafe_hover.webp"
                action Show("place_card", None, _("Cafe Diamond"), "work_cafe")
            if (unlock_movie_th == True and dayofweeknumber < 6) or (doctor_event == True and dayofweeknumber == 7 and timeslot == 1):
                imagebutton:
                    pos (418, 1194)
                    idle "gui/map/asakusa_movie_idle.webp"
                    hover "gui/map/asakusa_movie_hover.webp"
                    action Jump("doctor_movie")
            if unlock_dojo == True and dayofweeknumber < 6:
                imagebutton:
                    pos (130, 1578)
                    idle "gui/map/asakusa_dojo_idle.webp"
                    hover "gui/map/asakusa_dojo_hover.webp"
                    action Jump("dojo")
            imagebutton:
                pos (2277, 285)
                idle "gui/map/asakusa_shrine_idle.webp"
                hover "gui/map/asakusa_shrine_hover.webp"
                action Show("place_card", None, _("Asakusa Shrine"), "shrine")

            # Places that are not open yet: Naomi says so instead of nothing happening
            if not ((unlock_movie_th == True and dayofweeknumber < 6) or (doctor_event == True and dayofweeknumber == 7 and timeslot == 1)):
                use locked_place(418, 1194, 582, 412)
            if not (unlock_dojo == True and dayofweeknumber < 6):
                use locked_place(130, 1578, 380, 287)

            # "New" tags
            use new_tag("shrine", 3060, 300, 180)
            use new_tag("cafe", 1950, 1744, 180)

    if jp_lang == True:
        image im.Scale("gui/map/asakusa_frame_jp.webp", 1920, 1080)
    else:
        image im.Scale("gui/map/asakusa_frame.webp", 1920, 1080)


    use map_clock

    # Button to navigate to Ginza map
    use map_sign("ginza", "To\nCentral\nTokyo", "ginza_large", 0.0, 59, pulse=(not ginza_visited or any_new(GINZA_PLACES)), new=any_new(GINZA_PLACES))
    
    # Button to zoom out
    vbox:
        xalign 1.0
        yalign 1.0
        imagebutton:
            idle im.Scale("gui/zoomout_idle.png", 200, 200)
            hover im.Scale("gui/zoomout_hover.png", 200, 200)
            action Jump("asakusa_small")

    use back_button(always=True)

screen asakusa_small():
    # modal True
    
    # Toggle the day_display off
    on "show" action SetVariable("day_display", False)
    on "hide" action SetVariable("day_display", True)

    imagemap:
        idle im.Scale("gui/map/asakusa_idle.webp", 1920, 1080)
        hover im.Scale("gui/map/asakusa_hover.webp", 1920, 1080)
        if jp_lang == True:
            ground im.Scale("gui/map/asakusa_ground_jp.webp",1920,1080)
        else:
            ground im.Scale("gui/map/asakusa_ground.webp", 1920, 1080)
        
        hotspot(692, 799, 311, 251) action Show("place_card", None, _("Cafe Diamond"), "work_cafe")
        if (unlock_movie_th == True and dayofweeknumber < 6) or (doctor_event == True and dayofweeknumber == 7 and timeslot == 1):
            hotspot(418, 1194, 582, 412) action Jump("doctor_movie")
        if unlock_dojo == True and dayofweeknumber < 6:
            hotspot(109, 1572, 394, 413) action Jump("dojo")
        hotspot(1133, 160, 581, 222) action Show("place_card", None, _("Asakusa Shrine"), "shrine")

    # Movie theatre and dojo can't be entered from this map yet (the hotspots above
    # use the zoomed-in map's numbers, so they sit off screen). When the places are
    # ready, use (209, 597, 291, 206) and (54, 786, 197, 206) for their hotspots.
    use locked_place(209, 597, 291, 206)
    use locked_place(54, 786, 197, 206)

    if jp_lang == True:
        image im.Scale("gui/map/asakusa_frame_jp.webp", 1920, 1080)
    else:
        image im.Scale("gui/map/asakusa_frame.webp", 1920, 1080)

    # "New" tags
    use new_tag("shrine", 1530, 150)
    use new_tag("cafe", 975, 872)

    use map_clock

    # Button to navigate to Ginza map
    use map_sign("ginza", "To\nCentral\nTokyo", "ginza_small", 0.0, 59, pulse=(not ginza_visited or any_new(GINZA_PLACES)), new=any_new(GINZA_PLACES))

    # Button to zoom in
    vbox:
        xalign 1.0
        yalign 1.0
        imagebutton:
            idle im.Scale("gui/zoomin_idle.png", 200, 200)
            hover im.Scale("gui/zoomin_hover.png", 200, 200)
            action Jump("asakusa_large")

    use back_button(always=True)

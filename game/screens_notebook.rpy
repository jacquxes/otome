## Signs for a good choice #####################################################
## A small sign appears beside him, then goes away by itself.
##
##   show screen musician_sign                -> two notes rise
##   show screen merchant_sign                -> his seal is pressed
##   show screen merchant_sign(1000, 250)     -> the same, somewhere else
##
## x, y = where it starts. The movements are in script.rpy (note_rise, seal_press).

screen musician_sign(x=1320, y=340):
    on "show" action Play("sound", "musician_note.mp3")
    add "musician_note" at note_rise(x, y)
    add "musician_note" at note_rise(x + 110, y - 50, 0.6, 0.35)
    timer 2.8 action Hide("musician_sign")

screen merchant_sign(x=1290, y=250):
    on "show" action Play("sound", "merchant_seal.mp3")
    add "merchant_seal" at seal_press(x, y, 0.6)
    timer 2.5 action Hide("merchant_sign")


## Naomi's notebook ############################################################
## She writes a line when she meets him, and after each key choice. The player
## reads it in the bedroom.
##
##   $ write_note("musician", "What she did.")        -> a line
##   $ write_note("musician", "What she did.", True)  -> a line and his mark
##   $ write_memory("What came back to her.")         -> a line on her own page
##
## "Next", at the bottom of his page, is where to go next. It isn't written down:
## it's worked out from the story each time (musician_next_step and
## merchant_next_step, below). If a scene moves to another place, dish or day,
## change its step too.
##
## Her own page is about the real world. She doesn't know that yet, so its lines
## only wonder. Its photo is the cat from the opening, and it gets clearer.

default notebook = {"musician": [], "merchant": []}
default notebook_memories = []

# The page it opens on: whoever she wrote about last
default notebook_page = "musician"

# The pages with a line the player hasn't read
default notebook_unread = []

# The last "Next" the player has read on each page
default notebook_next_read = {}

init python:

    def write_note(char, line, good=False):
        store.notebook[char].append((line, good))
        notebook_mark_new(char)

    def write_memory(line):
        # Each memory only comes back once
        if (line, False) not in store.notebook_memories:
            store.notebook_memories.append((line, False))
            notebook_mark_new("memory")

    def notebook_mark_new(page):
        store.notebook_page = page
        if page not in store.notebook_unread:
            store.notebook_unread.append(page)

    def notebook_lines(page):
        return notebook_memories if page == "memory" else notebook[page]

    # The people she has met, and her own page once she has written on it
    def notebook_pages():
        return [p for p in ("musician", "merchant", "memory")
            if notebook_lines(p) or encounters.get(p, 0) > 0]

    # A new line, or a new "Next"
    def notebook_is_new(page):
        step = notebook_next(page)
        return page in notebook_unread or (step is not None and notebook_next_read.get(page) != step[0])

    def notebook_any_new():
        return any(notebook_is_new(p) for p in notebook_pages())

    def notebook_name(page):
        if page == "musician":
            return musician_name
        if page == "merchant":
            return merchant_name
        return "???"

    def turn_to_page(page):
        store.notebook_page = page
        if page in store.notebook_unread:
            store.notebook_unread.remove(page)
        step = notebook_next(page)
        if step is not None:
            store.notebook_next_read[page] = step[0]

    # Opens on the newest line, or on a page with a new "Next"
    def open_notebook():
        page = notebook_page
        if not notebook_is_new(page):
            page = next((p for p in notebook_pages() if notebook_is_new(p)), page)
        turn_to_page(page)

    # How blurred her photo is. It's fully clear after 10 memories.
    def notebook_blur():
        return max(0, 30 - 3 * len(notebook_memories))

    def notebook_marks(char):
        return len([n for n in notebook[char] if n[1]])

    # His photo gets warmer as she collects his marks (0, 3 and 6)
    def notebook_photo(char):
        marks = notebook_marks(char)
        faces = notebook_faces[char]
        return faces[2] if marks >= 6 else faces[1] if marks >= 3 else faces[0]

## Next #######################################################################
## Each step is ("a short name", "what she writes"). A new name puts a "!" on the
## book, so a line that only changes its day ("on Monday" -> "tomorrow") doesn't.
## None = nothing to do for now.
##
## The notebook is only read in the evening, so "too late" means from tomorrow.

init python:

    def notebook_next(page):
        if page == "musician":
            return musician_next_step()
        if page == "merchant":
            return merchant_next_step()
        return None

    # "tomorrow", "on Saturday" (this week) or "on Saturday the 20th"
    def notebook_day(date):
        days = date - calendar_today()
        if days == 1:
            return "tomorrow"
        name = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")[(date - 1) % 7]
        if days < 7:
            return "on " + name
        ending = "th" if 10 < date < 14 else {1: "st", 2: "nd", 3: "rd"}.get(date % 10, "th")
        return "on {} the {}{}".format(name, date, ending)

    def musician_next_step():
        met = encounters["musician"]
        if met == 0 or totaldays == 0:
            return None
        tomorrow = calendar_today() + 1

        if met == 1:
            return ("theatre_1", "Go to the Imperial Theatre in Ginza, where Hideo performs.")
        if met == 2:
            return ("pudding_2", "Put pudding on the cafe menu, and ask Hideo about his fans when he comes.")
        if met == 3:
            return ("theatre_3", "Take some pudding to the Imperial Theatre.")
        if met == 4:
            return ("pudding_4", "Put pudding on the cafe menu. Hideo should be in for his usual.")
        if met == 5:
            return ("theatre_5", "Take more pudding to the Imperial Theatre, and look for Hideo.")
        if met == 6:
            return ("pudding_6", "Put pudding on the cafe menu, and have one ready for Hideo.")
        if met == 7:
            return ("theatre_7", "Go to the Imperial Theatre. Our song still needs an ending.")
        if met == 8:
            # He invites her up to Friday the 19th (musician_8_condition)
            if tomorrow <= 19:
                return ("theatre_8", "See Hideo at the Imperial Theatre before his next show.")
            return ("theatre_8_late", "Go and see Hideo at the Imperial Theatre. It's been a while.")
        if met == 9:
            if not flag("musician_show_seen"):
                return ("show", "Hideo's show is {}. He asked me to come.".format(
                    notebook_day(calendar_events.get("cello_show", next_date(6, 13)))))
            if not flag("musician_cafe_night_seen"):
                return ("cafe_night", "The cafe night is {}.".format(
                    notebook_day(calendar_events.get("cafe_night", next_date(3)))))
            return ("pudding_9", "Keep pudding on the cafe menu, in case Hideo comes back.")
        if met == 10:
            # After the day of Kirako's message, he has said yes to the orchestra
            if flag("musician_last_chance"):
                return ("theatre_10_late", "I didn't make it to the theatre. Find Hideo there, or put pudding on the cafe menu.")
            return ("theatre_10", "Go to the Imperial Theatre soon. Hideo wants me there when he gives the orchestra his answer.")
        if musician_event == 3:
            if "dress_modern" in wardrobe_dress:
                return ("date", "Hideo's picking me up {} evening. Wear the artistic kimono.".format(
                    notebook_day(next_date(7))))
            return ("date", "Hideo's picking me up {} evening. The department store might have an artistic kimono.".format(
                notebook_day(next_date(7))))
        if met == 11:
            # He asks her out over pudding. From the 28th he comes by himself
            return ("pudding_11", "Put pudding on the cafe menu, and see how Hideo's doing.")
        if musician_concert_date() == CONCERT_DAY and not flag("musician_cafe_show_seen"):
            return ("concert", "Hideo's playing at the cafe {}.".format(notebook_day(CONCERT_DAY)))
        if flag("musician_stays_cellist") and not flag("musician_cafe_show_seen"):
            return ("concert", "Hideo's playing at the cafe {}.".format(notebook_day(LAST_DAY)))
        return ("last_day", "Hideo will be at the cafe {}, my last day.".format(notebook_day(LAST_DAY)))

    # The next day Yujiro can be at his desk late (merchant_6_condition)
    def merchant_6_date():
        for date in range(calendar_today() + 1, LAST_DAY - 1):
            weekday = (date - 1) % 7 + 1
            if weekday >= 5:
                continue
            if weekday == 3 and flag("musician_show_seen") and not flag("musician_cafe_night_seen"):
                continue
            if encounters["musician"] == 11 and date >= 28:
                continue
            return date
        return None

    def merchant_next_step():
        met = encounters["merchant"]
        if met == 0 or totaldays == 0:
            return None
        tomorrow = calendar_today() + 1

        if merchant_ending:
            if flag("merchant_delivery_told"):
                return ("last_day", "Go to Yujiro's office {}, my last day. He wants me there.".format(
                    notebook_day(LAST_DAY)))
            return ("after_dance", "See Yujiro again, at his office, or at the cafe over coffee.")
        if merchant_event:
            if "dress_flapper" in wardrobe_dress:
                return ("dance", "The dance with Yujiro is {}. Wear the dancing dress.".format(
                    notebook_day(next_date(6))))
            return ("dance", "The dance with Yujiro is {}. Look for a dancing dress at the department store.".format(
                notebook_day(next_date(6))))

        if met == 1:
            return ("coffee_1", "Put coffee on the cafe menu. The director might be the type.")
        if met == 2:
            return ("coffee_2", "Keep coffee on the cafe menu, in case the director comes back.")
        if met == 3:
            return ("office_3", "Go to Yujiro's office in Ginza, and hear his proposal.")
        if met == 4:
            if "Steak" not in unlocked_menu:
                return ("cook_steak", "Try a new recipe at the cafe. Yujiro wants a dish for both foreign guests and locals.")
            return ("steak_4", "Put the steak on the cafe menu, so Yujiro can try it.")
        if met == 5:
            return ("office_5", "Go to Yujiro's office to talk about the move.")
        if met == 6:
            date = merchant_6_date()
            if date is None:
                return ("office_6", "Drop by Yujiro's office.")
            return ("office_6", "Drop by Yujiro's office {}.".format(notebook_day(date)))
        if met == 7:
            return ("office_7", "Go to Yujiro's office, and ask how the meeting went.")
        if met == 8:
            return ("office_8", "Take a steak to Yujiro's office. The president wants to taste it.")
        if met == 9:
            return ("steak_9", "Put the steak on the cafe menu. Yujiro said he'd come by.")
        if met == 10:
            if not flag("merchant_tally_seen"):
                return ("steak_10", "Put the steak on the cafe menu, and count how many we sell.")
            return ("steak_10_visit", "Put the steak on the cafe menu. Yujiro's bringing the president.")
        # He asks her to the dance up to Saturday the 27th (merchant_11_condition)
        if tomorrow > 27:
            return ("office_late", "The last Saturday dance is over. Drop by Yujiro's office anyway.")
        if not flag("merchant_endo_heard"):
            return ("hear_endo", "Yujiro's roof can't hold the rides. Work a shift, and listen to what the customers say.")
        return ("office_11", "Tell Yujiro about Mr Endo, at his office.")

define notebook_faces = {
    "musician": ["musician shy2", "musician shy", "musician happy"],
    "merchant": ["merchant frown", "merchant thinking", "merchant smile"],
}

# The part of his picture that is on the photo: x, y, width, height
define notebook_crop = {
    "musician": (575, 80, 800, 800),
    "merchant": (410, 110, 800, 800),
}

# How high each note sits on Hideo's line of music
define notebook_tune = [30, 15, 45, 0, 30, 60, 15, 45, 0]

# How crooked each of Yujiro's seals is
define notebook_tilt = [-6, 4, -2, 7, -4, 3, -7, 2, 5]

# The "!" for something new: the same tag and bounce as on the map
# x, y = its middle
screen new_mark(x, y, size=80):
    add im.Scale("gui/map/new_tag.png", size, size) at new_bounce:
        xpos x ypos y xanchor 0.5 yanchor 0.5

screen notebook():
    modal True
    zorder 5

    $ page = notebook_page
    $ marks = 0 if page == "memory" else notebook_marks(page)

    add Solid("#1a100acc")
    add "gui/notebook_open.png" xpos 130 ypos 60

    ## Left page: his name, photo and marks
    text notebook_name(page):
        xpos 555 xanchor 0.5 ypos 120
        size 84 font "Staatliches-Regular.ttf" color "#3b2a1a"

    fixed:
        xpos 555 xanchor 0.5 ypos 240
        xysize (430, 430)
        at transform:
            rotate_pad False rotate -2
        add Solid("#3b2a1a55") xpos 5 ypos 6
        add Solid("#fffdf6")
        add Solid("#cdb892") xpos 15 ypos 15 xysize (400, 400)
        if page == "memory":
            fixed:
                xpos 15 ypos 15 xysize (400, 400)
                at transform:
                    crop (0, 0, 400, 400)
                add Transform("bg opening 1", crop=(545, 110, 880, 880), xysize=(400, 400)):
                    at transform:
                        blur notebook_blur()
        else:
            add Transform(notebook_photo(page), crop=notebook_crop[page], xysize=(400, 400)) xpos 15 ypos 15

    if page == "memory":
        text _("What was I doing before this?"):
            xpos 555 xanchor 0.5 ypos 760 xmaximum 600
            size 40 font gui.text_font color "#3b2a1a" textalign 0.5

    elif page == "musician":
        # One note on the line of music for each good choice
        fixed:
            xpos 235 ypos 760
            for i in range(5):
                add Solid("#3b2a1a88") xysize (640, 3) ypos (i * 30)
            for i in range(marks):
                add "musician_note" zoom 0.42 anchor (26, 71) xpos (45 + i * 68) ypos (90 - notebook_tune[i % 9])
    else:
        # One seal for each good choice
        fixed:
            xpos 235 ypos 715
            for i in range(marks):
                add "merchant_seal" zoom 0.5 rotate notebook_tilt[i % 9] anchor (0.5, 0.5) xpos (64 + (i % 5) * 128 + (i // 5) * 64) ypos (55 + (i // 5) * 112)

    ## Right page: what she wrote, and where to go next
    $ step = notebook_next(page)
    $ lines_height = 580 if step else 810
    viewport id "notebook_lines":
        xpos 1010 ypos 130
        xysize (720, lines_height)
        draggable True
        mousewheel True
        yinitial 1.0
        vbox:
            spacing 26
            for line, good in notebook_lines(page):
                text line:
                    size 36 font gui.text_font color "#3b2a1a"
                    xmaximum 690 line_spacing 4

    # Only shows when there is more to scroll to
    vbar value YScrollValue("notebook_lines"):
        xpos 1740 ypos 130
        xysize (10, lines_height)
        base_bar Solid("#3b2a1a22")
        thumb Solid("#3b2a1a88")
        unscrollable "hide"

    if step:
        add Solid("#3b2a1a44") xpos 1010 ypos 735 xysize (690, 3)
        text _("Next"):
            xpos 1010 ypos 755
            size 48 font "Staatliches-Regular.ttf" color "#a02c22"
        text step[1]:
            xpos 1010 ypos 815 xmaximum 690
            size 36 font gui.text_font color "#3b2a1a" line_spacing 4

    ## Tabs, once she has written on more than one page
    if len(notebook_pages()) > 1:
        for i, p in enumerate(notebook_pages()):
            button:
                xpos 1782 ypos (150 + i * 90)
                xysize (128, 74)
                background ("#fbf3dc" if p == page else "#cdb892")
                action Function(turn_to_page, p)
                text notebook_name(p) size 30 font gui.text_font color "#3b2a1a" xalign 0.5 yalign 0.5
            if notebook_is_new(p):
                use new_mark(1890, 156 + i * 90, 44)

    imagebutton:
        xalign 0 yalign 0
        idle im.FactorScale("images/back.png",0.5,0.5)
        hover im.FactorScale(im.MatrixColor("images/back.png",im.matrix.brightness(0.2)),0.5,0.5)
        action Hide("notebook")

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
    add "musician_note_flash" at note_rise(x, y)
    add "musician_note_flash" at note_rise(x + 110, y - 50, 0.6, 0.35)
    timer 3.4 action Hide("musician_sign")

screen merchant_sign(x=1290, y=250):
    on "show" action Play("sound", "merchant_seal.mp3")
    add "merchant_seal_flash" at seal_press(x, y, 0.6)
    timer 3.4 action Hide("merchant_sign")


## Naomi's notebook ############################################################
## She writes a line when she meets him, and after each key choice. The player
## reads it in the bedroom.
##
##   $ write_note("musician", "What she did.")        -> a line
##   $ write_note("musician", "What she did.", True)  -> a line and his mark
##   $ write_clue("musician", 2)                      -> his second memory
##
## "Next", at the bottom of his page, is where to go next. It isn't written down:
## it's worked out from the story each time (musician_next_step and
## merchant_next_step, below). If a scene moves to another place, dish or day,
## change its step too.
##
## "Have I met him before?" has three memories for each person, from small to big:
## something's familiar, a place, and what she left unfinished. The words are in
## notebook_clues, below. "Who is he?" is only answered in his real-world ending.
##
## Her own page ("???") is about what she was doing before this. Its photo is the cat
## from the opening, torn into six pieces. Any five memories, from anyone, fill in the
## outside. The cat only comes back when she wakes up (notebook_ending).
## She doesn't know it's the real world, so the lines only wonder.

## Kirako and Maachan share a page ("kirako"): a paw print for each good choice, and
## what Maachan brought. Their scenes are in script_05_kirako.rpy.

default notebook = {"musician": [], "merchant": [], "kirako": []}
default notebook_found = {"musician": [], "merchant": [], "kirako": [], "memory": []}

# Not shown any more. Shiro's scenes still write here: give him a page and three
# memories when his route opens. Saves from before this also keep their memories here.
default notebook_memories = []

# The page it opens on: whoever she wrote about last
default notebook_page = "musician"

# The pages with a line the player hasn't read
default notebook_unread = []

# The last "Next" the player has read on each page
default notebook_next_read = {}

init python:

    def write_note(char, line, good=False):
        # setdefault and get: saves from before Kirako's page don't have it
        store.notebook.setdefault(char, []).append((line, good))
        notebook_mark_new(char)

    def write_clue(page, number):
        # Each memory only comes back once
        if clue_found(page, number):
            return
        store.notebook_found.setdefault(page, []).append(number)
        # These two are on Kirako's page (notebook_lines)
        if page == "memory" and number in (2, 4):
            notebook_mark_new("kirako")
        # It adds a piece to the photo too
        notebook_mark_new("memory")
        notebook_mark_new(page)

    def write_memory(line):
        if (line, False) not in store.notebook_memories:
            store.notebook_memories.append((line, False))

    def clue_found(page, number):
        if number in notebook_found.get(page, []):
            return True
        # A save from before notebook_clues
        old = notebook_clues[page][number - 1][2]
        return bool(old) and any(line.startswith(old) for line, good in notebook_memories)

    def clues_found(page):
        return [n for n in range(1, len(notebook_clues[page]) + 1) if clue_found(page, n)]

    # How many outside pieces of the photo she has
    def notebook_pieces():
        return min(5, sum(len(clues_found(p)) for p in notebook_clues))

    # "What I have so far": her last memory of each person
    def notebook_rows(awake=None):
        rows = []
        # The Kirako ending where she wakes up (kirako_ending_irl)
        if awake == "kirako":
            rows.append(("Kirako", notebook_people["kirako"]["answer"]))
        elif clue_found("memory", 4):
            rows.append(("Kirako", notebook_clues["memory"][3][1]))
        elif clues_found("kirako"):
            rows.append(("Kirako", notebook_clues["kirako"][clues_found("kirako")[-1] - 1][1]))
        elif clue_found("memory", 2):
            rows.append(("Kirako", notebook_clues["memory"][1][1]))
        for char in ("musician", "merchant"):
            found = clues_found(char)
            if char == awake:
                rows.append((notebook_name(char), notebook_people[char]["answer_short"]))
            elif found:
                rows.append((notebook_name(char), notebook_clues[char][found[-1] - 1][1]))
        if clue_found("memory", 3):
            rows.append((_("My mother"), notebook_clues["memory"][2][1]))
        return rows

    def notebook_mark_new(page):
        store.notebook_page = page
        if page not in store.notebook_unread:
            store.notebook_unread.append(page)

    def notebook_lines(page):
        if page == "memory":
            return clues_found("memory")
        lines = notebook.get(page, [])
        if page == "kirako":
            # The first day, and breakfast on the last day
            if clue_found("memory", 2):
                lines = [(_("Kirako looks familiar. She says she knew my mother."), False)] + lines
            if clue_found("memory", 4):
                lines = lines + [(_("Maachan ran out. She said I don't have to chase anymore. Chase what?"), False)]
        return lines

    # The people she has met, and her own page once she has written on it
    def notebook_pages():
        return [p for p in ("musician", "merchant", "kirako", "memory")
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
        if page == "kirako":
            return _("Kirako & Maachan")
        return "???"

    # The tab is too small for both names
    def notebook_tab(page):
        return "Kirako" if page == "kirako" else notebook_name(page)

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

    def notebook_marks(char):
        return len([n for n in notebook.get(char, []) if n[1]])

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
        # He told her so after the concert (musician_12_goodnight)
        if flag("musician_cafe_show_seen") and relationship_points["musician"] >= 6:
            return ("last_day_saved", "Meet Hideo at the cafe {} evening. He's saved something for me.".format(
                notebook_day(LAST_DAY)))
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
            if flag("merchant_sold_recipe") and not flag("merchant_roof_hint_seen"):
                return ("roof_next", "Yujiro's roof can't hold the rides. See him at his office, and listen to what the customers say at the cafe.")
            return ("hear_endo", "Yujiro's roof can't hold the rides. Work a shift, and listen to what the customers say.")
        return ("office_11", "Tell Yujiro about Mr Endo, at his office.")

## Memories ###################################################################
## Each one is (on his page, on the "???" page, how it began in older saves)

define notebook_clues = {
    "musician": [
        (_("I hummed the part of his song he can't finish. How did I know it?"),
            _("A song I already knew."), "I hummed the part"),
        (_("A classroom, late sun. Someone was practising, and I was listening."),
            _("A classroom, after school."), "Saw a classroom"),
        (_("I hummed that ending once, in the classroom. Whose hands were those?"),
            _("Someone's hands, playing our song."), "Finished our song"),
    ],
    "merchant": [
        (_("'Thanks for staying back with me.' Someone said that to me once. Who?"),
            _("Someone thanked me for staying back."), "'Thanks for staying back"),
        (_("A glowing screen, late at night. He told me to go home. I wanted to stay."),
            _("A glowing screen, late at night."), "Dreamt of a glowing screen"),
        (_("'Stay by my side.' Someone at the next desk said that. Did I ever answer?"),
            _("Someone at the desk next to mine."), "'From now on, stay by my side.'"),
    ],
    # Maachan's three nights
    "kirako": [
        (_("Something soft, brushing past my ankles. Keys in my hand. When was that?"),
            _("Something soft, by my ankles."), ""),
        (_("A hallway at night. Someone left a light on for me. It wasn't this house."),
            _("Someone left a light on for me."), ""),
        (_("Two doors, side by side. Someone small was sitting outside mine."),
            _("Two doors, side by side."), ""),
    ],
    "memory": [
        ("", "", "I woke up in the cafe."),
        ("", _("She looks familiar."), "Kirako looks familiar."),
        ("", _("A Ferris wheel. She was too scared to look down."), "I rode a Ferris wheel"),
        # Breakfast on the last day (last_day_breakfast), written with write_memory.
        # She only sees it when the notebook opens at the end
        ("", _("She said I don't have to chase anymore. Chase what?"), "Maachan ran out, and my heart"),
    ],
}

# now = where they are, for stages 0 to 5 (get_stage in script.rpy)
define notebook_people = {
    "musician": {
        "now": [
            _("He comes to the cafe for the pudding."),
            _("He's quiet, but he talks to me."),
            _("He stays a little longer each time."),
            _("He plays me the parts he hasn't finished."),
            _("He looks for me first."),
            _("He saves his quiet moments for me."),
        ],
        "answer": _("My classmate. I still go to hear him play."),
        "answer_short": _("My classmate."),
    },
    "merchant": {
        "now": [
            _("He's the director of the department store."),
            _("He thinks I'm meddlesome."),
            _("He asks what I think, and he listens."),
            _("He likes it when I stay a while."),
            _("He waits for me to come by."),
            _("He tells me what he won't tell anyone else."),
        ],
        "answer": _("My senior at work. His desk is next to mine."),
        "answer_short": _("My senior at work."),
    },
    # By paw prints (kirako_points), 0 to 5
    "kirako": {
        "now": [
            _("She runs the cafe. He comes and goes."),
            _("She always has a plate ready. He finds the warm spots."),
            _("She always has a plate ready. He finds the warm spots."),
            _("She says she's only counting. He looks at me a lot."),
            _("She leaves a light on. He's waiting for something."),
            _("She leaves a light on. He's waiting for me."),
        ],
        "answer": _("My neighbour. It was her cat."),
    },
}

# Their photo, in the same size as the others' (notebook_crop)
image notebook_kirako = Composite((800, 800),
    (-225, 20), Transform("images/kirako/kirako happy.webp", zoom=0.62),
    (360, 330), Transform("images/cat/cat neutral.webp", zoom=0.34))

# "What I think", for 0 to 5 pieces of the photo
define notebook_thoughts = [
    _("I can't remember anything."),
    _("I can't remember anything."),
    _("I can't remember anything. But some things here feel familiar."),
    _("I keep remembering things that didn't happen here."),
    _("There's another place. I've been there before."),
    _("There's another place, and I left in the middle of something."),
]

define notebook_faces = {
    "musician": ["musician shy2", "musician shy", "musician happy"],
    "merchant": ["merchant frown", "merchant thinking", "merchant smile"],
}

# The part of his picture that is on the photo: x, y, width, height
define notebook_crop = {
    "musician": (575, 80, 800, 800),
    "merchant": (410, 110, 800, 800),
}

# The dishes he can have as his usual: name, picture, and the part of it with the dish
define notebook_menu = {
    "Pudding": (_("Pudding"), "images/cafe/Pudding.webp", (279, 53, 708, 453)),
    "Coffee": (_("Coffee"), "images/cafe/Coffee.webp", (383, 144, 488, 310)),
    "Steak": (_("Steak"), "images/cafe/Steak.webp", (140, 138, 973, 422)),
}

init python:
    # Naomi only writes down what he has already ordered
    def notebook_dishes(page):
        found = []
        if page == "musician" and encounters["musician"] >= 1:
            found.append("Pudding")
        if page == "merchant":
            if encounters["merchant"] >= 2:
                found.append("Coffee")
            # He tastes it in merchant_4. If she sells the recipe, it's off the menu
            if encounters["merchant"] >= 5 and "Steak" in unlocked_menu:
                found.append("Steak")
        return [notebook_menu[dish] for dish in found]

# How high each note sits on Hideo's line of music
define notebook_tune = [30, 15, 45, 0, 30, 60, 15, 45, 0]

# How crooked each of Yujiro's seals is
define notebook_tilt = [-6, 4, -2, 7, -4, 3, -7, 2, 5]

# The middle of each of his squares: five, then four. If his route gets more than
# nine good choices in one playthrough, add a square here and a tilt above.
define notebook_squares = [(88, 55), (204, 55), (320, 55), (436, 55), (552, 55),
    (146, 171), (262, 171), (378, 171), (494, 171)]

# The "!" for something new: the same tag and bounce as on the map
# x, y = its middle
screen new_mark(x, y, size=80):
    add im.Scale("gui/map/new_tag.webp", size, size) at new_bounce:
        xpos x ypos y xanchor 0.5 yanchor 0.5

# The two open pages. The notebook and the endings both use this.
#   after   = the story is over, so there's no "Next"
#   answer  = "Who is he?" writes itself in
#   awake   = whose real-world ending it is. The cat is back in the photo
screen notebook_spread(page, after=False, answer=False, awake=None):
    $ marks = 0 if page == "memory" else notebook_marks(page)

    add "gui/notebook_open.webp" xpos 130 ypos 60

    ## Left page
    text notebook_name(page):
        xpos 555 xanchor 0.5 ypos 110
        size 84 font "Staatliches-Regular.ttf" color "#3b2a1a"

    if page == "memory":
        # The torn photo. Each picture has a 20 pixel border for its shadow
        fixed:
            xpos 235 ypos 205 xysize (640, 640)
            add "gui/notebook_photo_empty.png"
            for i in range(notebook_pieces()):
                add "gui/notebook_piece_%d.png" % (i + 1)
            if awake:
                add "gui/notebook_piece_6.png" at piece_drop
        text _("What was I doing before this?"):
            xpos 555 xanchor 0.5 ypos 860 xmaximum 640
            size 40 font gui.text_font color "#3b2a1a" textalign 0.5
    else:
        fixed:
            xpos 430 xanchor 0.5 ypos 215
            xysize (380, 380)
            at transform:
                rotate_pad False rotate -2
            add Solid("#3b2a1a55") xpos 5 ypos 6
            add Solid("#fffdf6")
            add Solid("#cdb892") xpos 14 ypos 14 xysize (352, 352)
            if page == "kirako":
                add Transform("notebook_kirako", crop=(0, 0, 800, 800), xysize=(352, 352)) xpos 14 ypos 14
            else:
                add Transform(notebook_photo(page), crop=notebook_crop[page], xysize=(352, 352)) xpos 14 ypos 14
        if page == "kirako":
            use notebook_brought
        else:
            use notebook_order(page)
        text notebook_people[page]["now"][min(kirako_points, 5) if page == "kirako" else get_stage(page)]:
            xpos 555 xanchor 0.5 ypos 625 xmaximum 620
            size 34 font gui.text_font color "#3b2a1a" textalign 0.5

        if page == "kirako":
            # Five paw prints, walking up the page. Faint until she earns them
            fixed:
                xpos 235 ypos 725
                for i in range(5):
                    add "maachan_paw" zoom 0.5 rotate (14 if i % 2 else 2) anchor (0.5, 0.5) pos (90 + i * 116, 150 if i % 2 else 70) alpha (1.0 if i < marks else 0.12)
        elif page == "musician":
            # One note on the line of music for each good choice
            fixed:
                xpos 235 ypos 790
                for i in range(5):
                    add Solid("#3b2a1a88") xysize (640, 3) ypos (i * 30)
                for i in range(marks):
                    add "musician_note" zoom 0.42 anchor (26, 71) xpos (45 + i * 68) ypos (90 - notebook_tune[i % 9])
        else:
            # A square for each good choice there is (9), and his seal in the ones she made
            fixed:
                xpos 235 ypos 725
                for x, y in notebook_squares:
                    add Solid("#3b2a1a88") anchor (0.5, 0.5) pos (x, y - 51) xysize (105, 3)
                    add Solid("#3b2a1a88") anchor (0.5, 0.5) pos (x, y + 51) xysize (105, 3)
                    add Solid("#3b2a1a88") anchor (0.5, 0.5) pos (x - 51, y) xysize (3, 99)
                    add Solid("#3b2a1a88") anchor (0.5, 0.5) pos (x + 51, y) xysize (3, 99)
                for i, (x, y) in enumerate(notebook_squares[:marks]):
                    add "merchant_seal" zoom 0.45 rotate notebook_tilt[i] anchor (0.5, 0.5) pos (x, y)

    ## Right page
    if page == "memory":
        use notebook_heading(_("What I have so far"), 115)
        vbox:
            xpos 1010 ypos 185 spacing 16
            for name, line in notebook_rows(awake):
                hbox:
                    text name:
                        size 40 font "Staatliches-Regular.ttf" color "#3b2a1a" min_width 200
                    text line:
                        size 32 font gui.text_font color "#3b2a1a" xmaximum 490 line_spacing 2
                add Solid("#3b2a1a22") xysize (690, 3)
        use notebook_heading(_("What I think"), 640)
        text (_("I was chasing a cat.") if awake else notebook_thoughts[notebook_pieces()]):
            xpos 1010 ypos 705 xmaximum 690
            size 38 font gui.text_font color "#3b2a1a" line_spacing 4
            if awake:
                slow_cps 14
    else:
        # What happened
        viewport id "notebook_lines":
            xpos 1010 ypos 115
            xysize (720, 260)
            draggable True
            mousewheel True
            yinitial 1.0
            vbox:
                spacing 18
                for line, good in notebook_lines(page):
                    text line:
                        size 31 font gui.text_font color "#3b2a1a"
                        xmaximum 690 line_spacing 2

        # Only shows when there is more to scroll to
        vbar value YScrollValue("notebook_lines"):
            xpos 1740 ypos 115
            xysize (10, 260)
            base_bar Solid("#3b2a1a22")
            thumb Solid("#3b2a1a88")
            unscrollable "hide"

        # Her three memories of him, and an empty space for each one still missing
        add Solid("#3b2a1a44") xpos 1010 ypos 392 xysize (690, 3)
        use notebook_heading(_("Have I met them before?") if page == "kirako" else _("Have I met him before?"), 408)
        for i, clue in enumerate(notebook_clues[page]):
            fixed:
                xpos (1010 + 15 * (i % 2)) ypos (466 + 92 * i)
                xysize (675, 82)
                if clue_found(page, i + 1):
                    add Solid("#3b2a1a44") xpos 3 ypos 4
                    add Solid("#fffdf6")
                    text clue[0]:
                        xpos 18 yalign 0.5 xmaximum 645
                        size 28 font gui.text_font color "#3b2a1a" line_spacing 0
                else:
                    add Solid("#3b2a1a16")
                    text "?":
                        align (0.5, 0.5)
                        size 40 font gui.text_font color "#3b2a1a66"
        hbox:
            xpos 1010 ypos 750 spacing 14
            text (_("Who is she?") if page == "kirako" else _("Who is he?")):
                size 32 font gui.text_font color "#a02c22"
            if answer:
                text notebook_people[page]["answer"]:
                    size 32 font gui.text_font color "#3b2a1a" xmaximum 500
                    slow_cps 14
            else:
                add Solid("#3b2a1a66") xysize (480, 3) yoffset 36

        # Where to go next
        $ step = None if after else notebook_next(page)
        if step:
            add Solid("#3b2a1a44") xpos 1010 ypos 808 xysize (690, 3)
            text _("Next"):
                xpos 1010 ypos 826
                size 44 font "Staatliches-Regular.ttf" color "#a02c22"
            text step[1]:
                xpos 1110 ypos 830 xmaximum 600
                size 31 font gui.text_font color "#3b2a1a" line_spacing 2

# What he usually has at the cafe, beside his photo. "?" until he has ordered it.
screen notebook_order(page):
    $ dishes = notebook_dishes(page)
    vbox:
        xpos 765 xanchor 0.5 ypos 228
        text _("Usual order"):
            xalign 0.5
            size 38 font "Staatliches-Regular.ttf" color "#3b2a1a"
        null height 12
        if dishes:
            for name, picture, crop in dishes:
                add Transform(picture, crop=crop, xysize=(210, 135 if len(dishes) == 1 else 100), fit="contain") xalign 0.5
                text name:
                    xalign 0.5
                    size 32 font gui.text_font color "#3b2a1a"
                null height 10
        else:
            fixed:
                xalign 0.5 xysize (170, 135)
                add Solid("#3b2a1a16")
                text "?":
                    align (0.5, 0.5)
                    size 40 font gui.text_font color "#3b2a1a66"

# Beside Kirako and Maachan's photo. "?" until he brings the key
screen notebook_brought():
    vbox:
        xpos 765 xanchor 0.5 ypos 228
        text _("From Maachan"):
            xalign 0.5
            size 38 font "Staatliches-Regular.ttf" color "#3b2a1a"
        null height 12
        if has_key():
            add Transform("images/inventory/key_back.webp", xysize=(210, 210)) xalign 0.5
        else:
            fixed:
                xalign 0.5 xysize (170, 135)
                add Solid("#3b2a1a16")
                text "?":
                    align (0.5, 0.5)
                    size 40 font gui.text_font color "#3b2a1a66"

screen notebook_heading(words, y):
    text words:
        xpos 1010 ypos y
        size 44 font "Staatliches-Regular.ttf" color "#3b2a1a"

# The cat drops into the hole
transform piece_drop:
    subpixel True
    anchor (0.5, 0.5) pos (320, 320)
    alpha 0.0 zoom 1.6 rotate 14 yoffset -120
    pause 0.8
    ease 1.4 alpha 1.0 zoom 1.0 rotate 0 yoffset 0

screen notebook():
    modal True
    zorder 5

    add Solid("#1a100acc")

    ## Tap anywhere outside the book to close it, like the calendar
    button:
        xysize (1920, 1080)
        background None
        keyboard_focus False
        action Hide("notebook")

    ## ...but not the pages, or the gaps around the tabs
    for spot in ((130, 60, 1660, 960), (1770, 130, 150, 90 * len(notebook_pages()) + 24)):
        button:
            area spot
            background None
            keyboard_focus False
            hover_sound None
            activate_sound None
            action NullAction()

    use notebook_spread(notebook_page)

    ## Tabs, once there is more than one page
    if len(notebook_pages()) > 1:
        for i, p in enumerate(notebook_pages()):
            button:
                xpos 1782 ypos (150 + i * 90)
                xysize (128, 74)
                background ("#fbf3dc" if p == notebook_page else "#cdb892")
                action Function(turn_to_page, p)
                text notebook_tab(p) size 30 font gui.text_font color "#3b2a1a" xalign 0.5 yalign 0.5
            if notebook_is_new(p):
                use new_mark(1890, 156 + i * 90, 44)

    imagebutton:
        xalign 0 yalign 0
        idle im.FactorScale("images/back.webp",0.5,0.5)
        hover im.FactorScale(im.MatrixColor("images/back.webp",im.matrix.brightness(0.2)),0.5,0.5)
        action Hide("notebook")

## At the end of the game #####################################################
## The notebook opens by itself, just before "Thank you for playing!", "Game over."
## or "Sweet dreams.". The player taps to go on.
##
## A man's page only shows if they end up together (6 points or more), and Kirako's
## only if she wakes up with them. Every other ending opens just the "???" page.
##
##   call notebook_ending("musician", awake=True) -> the answer and the cat
##   call notebook_ending("musician")             -> what's still missing
##   call notebook_ending()                       -> only the "???" page
##   call notebook_ending("kirako", awake=True)   -> Kirako and Maachan's page, then "???"

screen notebook_final(page, answer=False, awake=None):
    zorder 5
    add Solid("#000000")
    use notebook_spread(page, after=True, answer=answer, awake=awake)

## TEMPORARY, for playtesting: the red back arrow on the last notebook pages and on
## "Game over.", "Sweet dreams." and "Thank you for playing!". Change True to False before release.
define end_back_button = True

screen end_back():
    zorder 200
    use back_button(always=True)

label notebook_ending(char=None, awake=False):
    $ day_display = False
    $ guy_display = False
    window hide
    # Stays on for the notebook pages and the final words after them
    if end_back_button:
        show screen end_back
    if char:
        show screen notebook_final(char)
        with Dissolve(1.5)
        pause
        if awake:
            show screen notebook_final(char, answer=True)
            pause
    show screen notebook_final("memory")
    with Dissolve(1.0)
    pause
    if awake:
        show screen notebook_final("memory", awake=char)
        pause
    # Clear the last picture, so it doesn't show behind the final words
    scene black
    hide screen notebook_final
    with Dissolve(1.5)
    return

# The script of the game goes in this file.

# Flag for language
default jp_lang = False

define naomi_cheek_rgb = {"blush_pink":[1.7,1.0,1.7],"blush_orange":[1.0,1.0,1.0]}
define naomi_eye_rgb = {"shadow_blue":[0.6,0.8,1.0],"shadow_brown":[1.0,0.8,0.9],"shadow_orange":[1.1,1.1,1.0],"shadow_pink":[1.2,0.9,1.3]}
define naomi_lip_hsv = {"stick_pink":[-12,0.75,0.11],"stick_red":[-4,1.25,-0.3],"stick_orange":[0,1.0,0],"stick_peach":[-2,0.8,0.1]}

default cheek_color_r = 1.5
default cheek_color_g = 1.5
default cheek_color_b = 1.5

default eye_color_r = 1.15
default eye_color_g = 1.2
default eye_color_b = 1.2

default lip_color_h = 14
default lip_color_s = 0.85
default lip_color_v = 0.15

init python:

    # Create the functions to make Naomi's side image makeup dynamic
    def naomi_cheek_color(st,at,cheek):
        return im.MatrixColor(cheek, im.matrix.tint(cheek_color_r,cheek_color_g,cheek_color_b)), None
    
    def naomi_eye_color(st,at,eye):
        return im.MatrixColor(eye, im.matrix.tint(eye_color_r,eye_color_g,eye_color_b)), None

    def naomi_lip_color(st,at,lip):
        return im.MatrixColor(lip, im.matrix.hue(lip_color_h)*im.matrix.saturation(lip_color_s)*im.matrix.brightness(lip_color_v)), None

    # Glitch effect - https://github.com/Gouvernathor/renpy-ChromaGlitch
    class glitch(renpy.Displayable):
        """
        `randomkey`
            Follows the rules of the random modume's seed function.
            If not set, a random seed is generated when the transform is applied,
            and stays the same afterwards.
            If you want the effect to be random for each render operation, set to None.

        `chroma`
            Boolean, whether to apply the chromatic aberration effect.

        `minbandheight`
            Minimum height of each slice.

        `offset`
            The offset of each slice will be between -offset and offset pixels.

        `nslices`
            Number of slicings to do (the number of slices will be nslices + 1).
            Setting this to 0 is not supported.
            None (the default) makes it random.
        """

        NotSet = object()

        def __init__(self, child, *, randomkey=NotSet, chroma=True, minbandheight=1, offset=30, nslices=None, **properties):
            super().__init__(**properties)
            self.child = renpy.displayable(child)
            if randomkey is self.NotSet:
                randomkey = renpy.random.random()
            self.randomkey = randomkey
            self.chroma = chroma
            self.minbandheight = minbandheight
            self.offset = offset
            self.nslices = nslices

        def render(self, width, height, st, at):
            child = self.child
            child_render = renpy.render(child, width, height, st, at)
            cwidth, cheight = child_render.get_size()
            if not (cwidth and cheight):
                return child_render
            render = renpy.Render(cwidth, cheight)
            randomobj = renpy.random.Random(self.randomkey)
            chroma = self.chroma and renpy.display.render.models
            offset = self.offset
            minbandheight = self.minbandheight
            nslices = self.nslices
            if nslices is None:
                nslices = min(int(cheight/minbandheight), randomobj.randrange(10, 21))

            theights = sorted(randomobj.randrange(int(cheight)+1) for k in range(nslices)) # y coordinates demarcating all the strips
            offt = 0 # next strip's lateral offset
            fheight = 0 # sum of the size of all the strips added this far
            while fheight<cheight:
                # theight is the height of this particular strip
                if theights:
                    theight = max(theights.pop(0)-fheight, minbandheight)
                else:
                    theight = cheight-theight

                slice_render = child_render.subsurface((0, fheight, cwidth, theight))

                if offt and chroma:
                    for color_mask, chponder in (((False, False, True, True), 1.25), ((False, True, False, True), 1.), ((True, False, False, True), .75)):
                        chroma_render = slice_render.subsurface((0, 0, cwidth, theight))
                        chroma_render.add_property("gl_color_mask", color_mask)
                        render.blit(chroma_render, (round(offt*chponder), round(fheight)))

                else:
                    render.blit(slice_render, (offt, round(fheight)))

                fheight += theight
                if offt:
                    offt = 0
                else:
                    offt = randomobj.randrange(-offset, offset+1)

            return render

        def visit(self):
            return [self.child]

# Declare main character and set up layered image to customise display
define naomi = Character("Naomi", image="naomi", color="#702b00")
define config.side_image_tag = "naomi"
define config.tag_transform["naomi"] = Transform(zoom=0.5)
layeredimage side naomi:
    ## This will be her expressions. Filename must be side_naomi_base_[expression]
    group base auto:
        zoom 0.5
        attribute happy default
    ## This is for her blush. Filename must be side_naomi_blush_[expression]
    group blush auto:
        zoom 0.5
        attribute happy default:
            DynamicDisplayable(naomi_cheek_color, cheek="images/side/side_naomi_blush_happy.webp")
        attribute angry:
            DynamicDisplayable(naomi_cheek_color, cheek="images/side/side_naomi_blush_angry.webp")
        attribute blush:
            DynamicDisplayable(naomi_cheek_color, cheek="images/side/side_naomi_blush_blush.webp")
        attribute relieved:
            DynamicDisplayable(naomi_cheek_color, cheek="images/side/side_naomi_blush_relieved.webp")
        attribute sleepy:
            DynamicDisplayable(naomi_cheek_color, cheek="images/side/side_naomi_blush_sleepy.webp")
        attribute smirk:
            DynamicDisplayable(naomi_cheek_color, cheek="images/side/side_naomi_blush_smirk.webp")
        attribute surprised:
            DynamicDisplayable(naomi_cheek_color, cheek="images/side/side_naomi_blush_surprised.webp")
        attribute thinking:
            DynamicDisplayable(naomi_cheek_color, cheek="images/side/side_naomi_blush_thinking.webp")
        attribute troubled:
            DynamicDisplayable(naomi_cheek_color, cheek="images/side/side_naomi_blush_troubled.webp")
    ## This is for her eyeshadow. Filename must be side_naomi_eye_[expression]
    group eye auto:
        zoom 0.5
        attribute happy default:
            DynamicDisplayable(naomi_eye_color, eye="images/side/side_naomi_eye_happy.webp")
        attribute angry:
            DynamicDisplayable(naomi_eye_color, eye="images/side/side_naomi_eye_angry.webp")
        attribute blush:
            DynamicDisplayable(naomi_eye_color, eye="images/side/side_naomi_eye_blush.webp")
        attribute relieved:
            DynamicDisplayable(naomi_eye_color, eye="images/side/side_naomi_eye_relieved.webp")
        attribute sleepy:
            DynamicDisplayable(naomi_eye_color, eye="images/side/side_naomi_eye_sleepy.webp")
        attribute smirk:
            DynamicDisplayable(naomi_eye_color, eye="images/side/side_naomi_eye_smirk.webp")
        attribute surprised:
            DynamicDisplayable(naomi_eye_color, eye="images/side/side_naomi_eye_surprised.webp")
        attribute thinking:
            DynamicDisplayable(naomi_eye_color, eye="images/side/side_naomi_eye_thinking.webp")
        attribute troubled:
            DynamicDisplayable(naomi_eye_color, eye="images/side/side_naomi_eye_troubled.webp")
    ## This is for her lipstick. Filename must be side_naomi_lip_[expression]
    group lip auto:
        zoom 0.5
        attribute happy default:
            DynamicDisplayable(naomi_lip_color, lip="images/side/side_naomi_lip_happy.webp")
        attribute angry:
            DynamicDisplayable(naomi_lip_color, lip="images/side/side_naomi_lip_angry.webp")
        attribute blush:
            DynamicDisplayable(naomi_lip_color, lip="images/side/side_naomi_lip_blush.webp")
        attribute relieved:
            DynamicDisplayable(naomi_lip_color, lip="images/side/side_naomi_lip_relieved.webp")
        attribute sleepy:
            DynamicDisplayable(naomi_lip_color, lip="images/side/side_naomi_lip_sleepy.webp")
        attribute smirk:
            DynamicDisplayable(naomi_lip_color, lip="images/side/side_naomi_lip_smirk.webp")
        attribute surprised:
            DynamicDisplayable(naomi_lip_color, lip="images/side/side_naomi_lip_surprised.webp")
        attribute thinking:
            DynamicDisplayable(naomi_lip_color, lip="images/side/side_naomi_lip_thinking.webp")
        attribute troubled:
            DynamicDisplayable(naomi_lip_color, lip="images/side/side_naomi_lip_troubled.webp")
    ## Hair layer
    always:
        "side/side_naomi_[naomi_hair].webp" zoom 0.5
    ## Dress layer
    always:
        "side/side_naomi_[naomi_dress].webp" zoom 0.5

# Declare other characters used by this game. The color argument colorizes the
# name of the character.
define cat = Character("[cat_name]", color="#000000")
define config.tag_transform["cat"] = Transform(zoom=0.6, xalign=0.85)
define kirako = Character("[kirako_name]",image="kirako", color="#8f3d65")
define config.tag_transform["kirako"] = Transform(zoom=0.5, xalign=0.5)

define musician = Character("[musician_name]",image="musician", color="#4a5764")
define config.tag_transform["musician"] = Transform(zoom=0.5)
define merchant = Character("[merchant_name]",image="merchant", color="#151224")
define config.tag_transform["merchant"] = Transform(zoom=0.55)
define doctor = Character("[doctor_name]",image="doctor", color = "#006337")
define config.tag_transform["doctor"] = Transform(zoom=0.5)
define soldier = Character("[soldier_name]",image="soldier")
define fighter = Character("[fighter_name]",image="fighter")
define config.tag_transform["fighter"] = Transform(zoom=0.5)

define staff = Character("[dept_name]",image="staff", color="#000000")
define config.tag_transform["staff"] = Transform(zoom=0.5)
# At the counter her words are in a speech bubble (shop_say in screens_dept.rpy)
define staff_counter = Character(None,image="staff", screen="shop_say", what_style="shop_words")

define miko = Character("Shrine Maiden", image="miko", color="#000000")
define miko_counter = Character(None,image="miko", screen="shop_say", show_area=SHRINE_AREA, what_style="shop_words")

define nurse = Character("Nurse", image="nurse", color="#000000")
define config.tag_transform["nurse"] = Transform(zoom=0.6)

define ticketer = Character("Ticket Staff", color="#000000")
define conductor = Character("Conductor", color="#000000")
define customer = Character("Customer", color="#000000")
define fan = Character("Fan", color='#000000')
define father = Character("President", color="#000000")
define endo = Character("Mr Endo", color="#000000")

define stranger = Character("Stranger",image="stranger")
define config.tag_transform["stranger"] = Transform(zoom=0.5)

# ============================================
# CAFE MENU
# ============================================
default unlocked_menu = ["Pudding", "Coffee", "Cake", "Tea"]
default cafe_menu = []  # today's selected specials (max 3)

default all_menu = {
    "Pudding": True,
    "Cake": True,
    "Coffee": True,
    "Tea": True,
    "Katsudon": False,
    "Omurice": False,
    "Curry": False,
    "Steak": False,
}

default visit_reason = {}   # char -> menu item that brought them today



# ============================================
# HOW THE CAFE IS DOING
# ============================================
# cafe_health is hidden (0 to 100). The player sees it as customers in seats.
default cafe_health = 20
default cafe_customers = 3      # customers today: 3, 5 or 7
default kirako_noticed = 3      # customers when Kirako last gave out tips

define CAFE_BUSY = 40           # health needed for 5 customers
define CAFE_FULL = 70           # health needed for 7 customers (full house)

define CAFE_SHIFT = 3           # Naomi works a shift
define CAFE_NEW_DISH = 10       # a new dish goes on the menu
define CAFE_GOOD_NEWS = 10      # the story brings in customers
define CAFE_BAD_NEWS = -20      # the story drives customers away
define CAFE_COPIED = -10        # Fujiya copies the steak (Yujiro's keep path)
define CAFE_SETBACK_MAX = 25    # most the health can be after the missed cafe night

init -10 python:
    def cafe_picture(*groups):
        # The empty cafe with customer groups on top, back to front
        parts = [(0, 0), im.Scale("images/cafe/caferight_empty.webp", 1920, 1080)]
        for g in groups:
            parts += [(0, 0), im.Scale("images/cafe/customers_" + g + ".webp", 1920, 1080)]
        return im.Composite((1920, 1080), *parts)

init python:
    def change_cafe_health(amount):
        store.cafe_health = max(0, min(100, cafe_health + amount))

    def cafe_setback():
        # The missed cafe night: down to 3 customers, however well it was doing
        change_cafe_health(CAFE_BAD_NEWS)
        store.cafe_health = min(cafe_health, CAFE_SETBACK_MAX)

    def cafe_boom():
        # Hideo stays the cellist: his fans come back and every seat fills
        store.cafe_health = max(cafe_health, CAFE_FULL)

    def update_cafe_customers():
        # Called each morning and before each shift, so the number
        # of customers never changes in the middle of a scene
        if cafe_health >= CAFE_FULL:
            store.cafe_customers = 7
        elif cafe_health >= CAFE_BUSY:
            store.cafe_customers = 5
        else:
            store.cafe_customers = 3

    def fans_at_cafe():
        # Pudding brings Hideo's fans, from musician_3 until the missed cafe night.
        # They come back if he stays the cellist (musician_9b)
        return ("Pudding" in cafe_menu and encounters["musician"] >= 4
            and (not flag("musician_cafe_night_seen") or flag("musician_stays_cellist")))


# ============================================
# RECIPES
# ============================================
# dish: the ingredients it needs, and the story flag that has to be set first
define recipes = {
    "Steak":    {"ingredients": ["Beef", "Butter", "Soy Sauce", "Onion"], "needs": "merchant_new_dish",
                 "hint": "A steak, but with a Japanese twist."},
    "Katsudon": {"ingredients": ["Pork", "Egg", "Rice", "Breadcrumbs"], "needs": "katsudon_ready"},
    "Curry":    {"ingredients": ["Curry Powder", "Beef", "Potato", "Carrot", "Onion"], "needs": "curry_ready"},
    "Omurice":  {"ingredients": ["Rice", "Chicken", "Onion", "Egg", "Ketchup"], "needs": "omurice_ready"},
}

default pot = []   # what Naomi has put in the pot so far

# ============================================
# CHARACTERS
# ============================================
# Doctor's route not ready yet, so he never visits the cafe and the hospital stays closed.
# To reopen: default unlocked_chars = ["musician", "doctor"]
default unlocked_chars = ["musician"]

default item_to_character = {
    "Pudding": "musician",
    "Cake": "doctor",
    "Steak": "merchant",
    "Katsudon": "fighter",
    "Omurice": "soldier",
    "Coffee": ["merchant", "soldier","fighter"],
    "Tea": ["musician", "doctor","fighter"],
    "Curry": ["soldier", "fighter"],
}

# Story/key-scene progression counters
default encounters = {
    "musician": 0,
    "merchant": 0,
    "doctor": 0,
    "fighter": 0,
    "soldier": 0,
}

default location_visits = {
    "theatre": 0,
    "hospital": 0,
    "office": 0,
    "dojo": 0,
    "station": 0,
}

# Total interactions (key scenes + casual visits) - used for balancing
default total_visits = {
    "musician": 0,
    "merchant": 0,
    "doctor": 0,
    "fighter": 0,
    "soldier": 0,
}

# Tracks if a char already visited today
default visited_today = {
    "musician": False,
    "merchant": False,
    "doctor": False,
    "fighter": False,
    "soldier": False,
}

# Cafe encounters that override casual visits
# format: { char: { encounter_number: required_menu_item } }
default cafe_encounter_triggers = {
    "musician": {
        0: {"item": "Pudding", "condition": None},
        4: {"item": "Pudding", "condition": None},
        6: {"item": "Pudding", "condition": None},
        9: {"item": "Pudding", "condition": musician_9_condition},
        10: {"item": "Pudding", "condition": musician_answer_given},
        11: {"item": "Pudding", "condition": musician_11_condition},
    },
    "doctor": {
        0: {"item": "Cake", "condition": None}
    },
    "merchant": {
        1: {"item": "Coffee", "condition": None},
        4: {"item": "Steak", "condition": None},
        9: {"item": "Steak", "condition": merchant_9_condition},
        10: {"item": "Steak", "condition": merchant_10_condition},
    }
    # simple item-only example:
    # "doctor": {3: {"item": "Cake", "condition": None}},
}


# Tuning
define CATCHUP_CHANCE = 0.25


# ============================================
# RELATIONSHIP STAGE
# ============================================
init python:

    def add_point(char):
        relationship_points[char] = min(relationship_points[char] + 1, 15)

    # Each route gives 9 points at most. If that changes, change these too.
    def get_stage(char):
        pts = relationship_points[char]
        if pts >= 8:  return 5   # nearly every good choice
        if pts >= 6:  return 4   # close
        if pts >= 4:  return 3   # friends
        if pts >= 3:  return 2   # comfortable with her
        if pts >= 1:  return 1
        return 0

    def calc_demographics():
        total = sum(get_stage(c) for c in relationship_points)
        return min(int(total * (30.0 / 25.0)), 30)

default relationship_points = {
    "musician": 0,
    "doctor":   0,
    "merchant": 0,
    "fighter":  0,
    "soldier":  0,
}


# ============================================
# STORY FLAGS
# ============================================

default story_flags = {}

init python:
    def flag(name):
        return story_flags.get(name, False)

    def set_flag(name):
        story_flags[name] = True

# Set the flags for items in the game
default item1 = False
default tutorial_mode = True
default unlock_imp_th = False
default unlock_off_bldg = False
default unlock_hosp = False
default unlock_dojo = False
default unlock_movie_th = False
default musician_affection = 0
default musician_courage = 0
default musician_job = 0
default musician_choice = 0
default musician_event = 0
default musician_dream = False
default musician_ending = False
default merchant_affection = 0
default merchant_courage = 0
default merchant_job = 0
default merchant_choice = 0
default merchant_event = False
default merchant_dream = False
default merchant_ending = False
default fighter_affection = 0
default doctor_affection = 0
default doctor_courage = 0
default doctor_job = 0
default doctor_choice = 0
default doctor_event = False
default doctor_dream = False
default doctor_ending = False

# Flags to enable events
default enable_doctor_event_1 = False
default musician_show_seen = False
default pre_musician_event_1 = False
default pre_musician_event_2 = False
default enable_merchant_event_1 = False
default musician_5_seen = False


# ============================================
# MUSICIAN FLAGS
# ============================================

define MUSICIAN_INTRO_GAP = 1

# Condition functions for musician encounters
init python:

    def _musician_day_gate(flag_key, gap=None):
        if gap is None:
            gap = MUSICIAN_INTRO_GAP
        last_day = story_flags.get(flag_key, -9999)
        return (last_day - totaldays) >= gap

    def musician_8_gate():
        return _musician_day_gate("musician_1_day")

    def musician_show_today():
        # Never before musician_8, which raises the count to 9
        return (dayofweeknumber == 6 and musician_event == 1 and calendar_today() >= 13
            and encounters["musician"] >= 9)

    def musician_casual_paused():
        show_window = (flag("musician_show_seen") or musician_show_today()) and encounters["musician"] < 10
        # From the day Kirako passes on his message (he's at the theatre, giving
        # his answer), and on the day of his concert at the cafe
        answer_window = encounters["musician"] == 10 and flag("musician_last_chance")
        return show_window or musician_tower_today() or answer_window or musician_concert_today()

    def musician_8_condition():
        # The last show is on Saturday the 20th, which leaves time for
        # the cafe night and the rest of the route
        return calendar_today() <= 19

    def musician_8_branch():
        # Too late for the show: he tells her about it instead
        return "musician_8" if musician_8_condition() else "musician_8_late"

    def musician_show_missed_today():
        # The first weekday morning after a show she was never invited to.
        # Kirako shows her the paper, so she knows to go to the theatre
        return (encounters["musician"] == 8 and calendar_today() > 20
            and not flag("musician_paper_seen"))

    def musician_cafe_night_today():
        # The Wednesday evening after the show
        return (dayofweeknumber == 3 and flag("musician_show_seen")
            and not flag("musician_cafe_night_seen"))

    def musician_9_condition():
        return flag("musician_cafe_night_seen")

    def musician_9_blocked():
        encounters["musician"] += 1

    def musician_last_chance_today():
        # Naomi hasn't gone to the theatre since musician_9: Kirako passes on a message.
        # Only asked on weekday mornings, because the theatre is closed on weekends
        if encounters["musician"] != 10 or flag("musician_last_chance"):
            return False
        days_since_9 = story_flags.get("musician_9_day", -9999) - totaldays
        last_theatre_day = totaldays == 1
        return days_since_9 >= 3 or (last_theatre_day and days_since_9 >= 1)

    def musician_answer_given():
        # The day after Kirako's message, he has said yes to the orchestra
        return (encounters["musician"] == 10 and flag("musician_last_chance")
            and totaldays < story_flags.get("musician_last_chance_day", -9999))

    def musician_9_branch():
        return "musician_9b" if musician_answer_given() else "musician_9a"

    def musician_11_condition():
        # Up to the last Sunday: the date can be that same evening
        return calendar_today() <= 28

    def musician_visit_today():
        # If he hasn't asked her out yet (musician_11) by the evening of the last
        # Sunday, the 28th. Also the 29th and 30th, if she only settled things then
        return encounters["musician"] == 11 and 28 <= calendar_today() < LAST_DAY

    def musician_concert_date():
        # Hideo's night at the cafe is on the 30th. If he only gave the orchestra
        # his answer on the 30th or 31st, it's too late for that: the 31st
        if "musician_answer_day" not in story_flags:
            return CONCERT_DAY
        answered = LAST_DAY - story_flags["musician_answer_day"]
        return CONCERT_DAY if answered < CONCERT_DAY else LAST_DAY

    def musician_concert_days():
        # Days until it. 0 = tonight
        return musician_concert_date() - calendar_today()

    def musician_concert_today():
        # The evening of the 30th (musician_12), whoever she spends the last day with
        return (encounters["musician"] > 10 and calendar_today() == CONCERT_DAY
            and musician_concert_days() == 0 and not flag("musician_cafe_show_seen"))

    def musician_tower_today():
        return dayofweeknumber == 7 and musician_event == 3

    musician_encounter_table = {
        1: {"label": "musician_1"},
        3: {"label": "musician_3"},
        5: {"label": "musician_5"},
        7: {"label": "musician_7"},
        8: {"branch": musician_8_branch},
        10: {"branch": musician_9_branch},
    }

    # Theatre visits with no story scene: work on the song together
    song_sessions = ["song_session_ways", "song_session_spoon", "song_session_called"]
    song_sessions_show = ["song_session_seats", "song_session_nerves"]

    def next_song_session():
        waiting_for_show = encounters["musician"] == 9
        for name in (song_sessions_show if waiting_for_show else []) + song_sessions:
            if not flag(name):
                return name
        return "song_session_listen"

    def get_musician_action():
        entry = musician_encounter_table.get(encounters["musician"])
        if not entry:
            return None
        if "branch" in entry:
            return entry["branch"]()
        condition = entry.get("condition")
        if condition is None or condition():
            return entry["label"]
        elif "on_blocked" in entry:
            entry["on_blocked"]()
        return None

# ============================================
# MERCHANT FLAGS
# ============================================

default merchant_task_bag = []
default merchant_chat_bag = []
default merchant_offer_asked = False   # merchant_8: asked why he looked like that

# Naomi's share of the 3,000 yen for the steak recipe (sell path).
# The rest goes to the café. See claude/prices-review.md
define MERCHANT_RECIPE_SHARE = 200

# Condition functions for merchant encounters
init python:

    def next_merchant_task():
        # After the recipe is sold, the café isn't moving in, so its tasks are skipped
        sold = flag("merchant_sold_recipe")
        while True:
            if not merchant_task_bag:
                merchant_task_bag.extend([t for t in merchant_office_tasks
                    if not (sold and t in merchant_cafe_tasks)])
                renpy.random.shuffle(merchant_task_bag)
            task = merchant_task_bag.pop()
            if not (sold and task in merchant_cafe_tasks):
                return task

    # Yujiro's casual cafe chats, shuffled so they don't repeat until all are seen
    def next_merchant_chat():
        if not merchant_chat_bag:
            merchant_chat_bag.extend(["merchant_chat_time", "merchant_chat_seat",
                "merchant_chat_cat", "merchant_chat_work", "merchant_chat_taste"])
            renpy.random.shuffle(merchant_chat_bag)
        return merchant_chat_bag.pop()
    
    def merchant_6_condition():
        # Overnight scene needs a weekday next morning, and skips the evening,
        # so not on the day of Hideo's cafe night, or when he's coming to ask her out
        return (dayofweeknumber < 5 and totaldays > 1 and not musician_cafe_night_today()
            and not musician_visit_today())

    def merchant_7_condition():
        # The meeting was the day after merchant_6
        if flag("merchant_stayed_late"):
            return True
        return story_flags.get("merchant_6_day", -9999) - totaldays >= 1

    def merchant_casual_paused():
        # From the president tasting the steak (merchant_8) until the offer (merchant_9),
        # and on the keep path until his visit (merchant_10)
        return encounters["merchant"] in (9, 10)

    def merchant_9_condition():
        # The offer: a later day than the president tasting the steak (merchant_8)
        return story_flags.get("merchant_8_day", -9999) - totaldays >= 1

    def merchant_after_offer_day():
        # A later day than the offer (merchant_9)
        return story_flags.get("merchant_9_day", -9999) - totaldays >= 1

    def merchant_10_condition():
        # Keep path only: after Naomi's tally, on a later day than merchant_9
        if flag("merchant_sold_recipe") or not flag("merchant_tally_seen"):
            return False
        return merchant_after_offer_day()

    def merchant_11_condition():
        # Naomi has heard about Endo at the café.
        # The last dance is on Saturday the 27th
        return flag("merchant_endo_heard") and calendar_today() <= 27

    def recipe_sold(dish):
        # Dishes that belong to someone else now (Yujiro's sell path)
        return dish == "Steak" and flag("merchant_sold_recipe")

    merchant_encounter_table = {
        3: {"label": "merchant_3"},
        5: {"label": "merchant_5"},
        6: {"condition": merchant_6_condition, "label": "merchant_6"},
        7: {"condition": merchant_7_condition, "label": "merchant_7"},
        8: {"label": "merchant_8"},
        11: {"condition": merchant_11_condition, "label": "merchant_11"},
    }

    def get_merchant_action():
        entry = merchant_encounter_table.get(encounters["merchant"])
        if not entry:
            return None
        condition = entry.get("condition")
        if condition is None or condition():
            return entry["label"]
        return None
    
    # Weekends: the theatre and the office are only a choice when a story scene
    # is waiting there (see weekend_saturday and weekend_sunday)
    def weekend_theatre_due():
        if not unlock_imp_th:
            return False
        # Not musician_8 on a Saturday: he invites her to "this Saturday".
        # musician_8_late waits for a weekday, after Kirako has shown her the paper
        if encounters["musician"] == 8 and (dayofweeknumber == 6 or not musician_8_condition()):
            return False
        return get_musician_action() is not None

    def weekend_office_due():
        # After the dance, his next scene (merchant_12) waits for her last day
        if not unlock_off_bldg or merchant_ending:
            return False
        return get_merchant_action() is not None

    merchant_office_tasks = [
        "office_task_floor",
        "office_task_tableware",
        "office_task_prices",
        "office_task_hours",
        "office_task_roof",
    ]

    # Tasks about the café moving into the store (skipped on the sell path)
    merchant_cafe_tasks = [
        "office_task_floor",
        "office_task_tableware",
        "office_task_prices",
        "office_task_hours",
    ]

# ============================================
# CAFE PAUSE
# ============================================

init python:

    def casual_paused(char):
        if char == "musician":
            return musician_casual_paused()
        if char == "merchant":
            return merchant_casual_paused()
        return False

# ============================================
# ITEMS
# ============================================

# Inventory list
default inventory = {}
default stationery = ["pen","notebook"]
#default stationery = [["Pen",15,"An exquisitely made fountain pen with a firm grip."],["Notebook",5,"A brightly illustrated notebook with creamy lined pages for a comfortable writing experience."]]
default clothes = ["dress_cute","dress_hakama","dress_modern","dress_flapper","dress_prim"]
default accessories = ["hair_band","hair_hat","hair_flower","hair_ribbon","hair_bow","hand_round","hand_evening","hand_straw","hand_parasol","shoes_koppori","shoes_zori","shoes_heels","shoes_pumps","shoes_boots"]
default accessories2 = {"hair_band":[1584,440],"hair_hat":[1565,335],"hair_flower":[1484,620],"hair_ribbon":[1342,484],"hair_bow":[1608,700]}
default cosmetics = ["shadow_blue","shadow_brown","shadow_pink","shadow_orange","blush_pink","blush_orange","stick_pink","stick_orange","stick_red","stick_peach"]
default omamori = []
default o_charisma = 1
default o_intelligence = 1
default o_job = 1
default o_love = 1
default o_money = 1
default o_strength = 1

# Wardrobe list
default wardrobe_dress = ["dress_waitress"]
default wardrobe_shoes = ["shoes_geta"]
default wardrobe_hair = {}
default wardrobe_accessories = []
default wardrobe_eye = []
default wardrobe_cheek = []
default wardrobe_lip = []
default wardrobe_parasol = []
default naomi_dress = "dress_waitress"
default naomi_shoes = "shoes_geta"
default naomi_hair = "hair_base"
default naomi_accessories_left = ""
default naomi_accessories_right = ""
default naomi_cheek = ""
default naomi_eye = ""
default naomi_lip = ""

# Define images in inventory
image merchant_namecard = "images/merchant/namecard_flat.webp"
image merchant_namecard_front = "images/inventory/namecard.webp"
image omamori_charisma = Transform("images/inventory/omamori_charisma.webp",zoom=0.1)
image omamori_intelligence = Transform("images/inventory/omamori_intelligence.webp",zoom=0.1)
image omamori_job = Transform("images/inventory/omamori_job.webp",zoom=0.1)
image omamori_love = Transform("images/inventory/omamori_love.webp",zoom=0.1)
image omamori_money = Transform("images/inventory/omamori_money.webp",zoom=0.1)
image omamori_strength = Transform("images/inventory/omamori_strength.webp",zoom=0.1)
image ticket_back_new = Transform("images/inventory/ticket_back_new.webp",zoom=0.2)
image ticket_back_used = Transform("images/inventory/ticket_back_used.webp",zoom=0.2)
image ticket_front_new = Transform("images/inventory/ticket_front_new.webp",zoom=0.2)
image ticket_front_used = Transform("images/inventory/ticket_front_used.webp",zoom=0.2)

# Define and resize bg images
image bg opening 1 = Transform("images/bg opening 1.webp",zoom=0.5)
image bg opening 2 = Transform("images/bg opening 2.webp",zoom=0.5)
image bg cafeleft = im.Scale("images/cafe/cafeleft.webp", 1920, 1080)
# The cafe with 0, 3, 5 or 7 customers. The full-house pair goes first,
# so the man in the dark suit stays in front of them.
image bg caferight_empty = cafe_picture()
image bg caferight_base = cafe_picture("base")
image bg caferight_busy = cafe_picture("base", "busy")
image bg caferight_full = cafe_picture("full", "base", "busy")
# "bg caferight" picks the right one for how the cafe is doing today
image bg caferight = ConditionSwitch(
    "cafe_customers >= 7", "bg caferight_full",
    "cafe_customers >= 5", "bg caferight_busy",
    "True", "bg caferight_base")
image bg dept = im.Scale("images/bg dept.webp", 1920, 1080)
# The bedroom. The calendar on the wall is painted in
image bg bedroom = im.Scale("images/bg bedroom.webp",1920,1080)
image bg office = im.Scale("images/bg office.webp",1920,1080)
image bg hospital = im.Scale("images/bg hospital.webp",1920,1080)
image bg imperial theatre = im.Scale("images/bg imperial theatre.webp",1920,1080)
image bg ryounkaku = Transform("images/bg ryounkaku.webp",zoom=0.5)
image bg dancehall 1 = im.Scale("images/bg dancehall 1.webp",1920,1080)
image bg dancehall 2 = im.Scale("images/bg dancehall 2.webp",1920,1080)
image bg irl = im.Scale("images/bg irl.webp",1920,1080)
image bg movie = im.Scale("images/bg movie.webp",1920,1080)
image bg movie theatre = im.Scale("images/bg movie theatre.webp",1920,1080)
image bg kitchen = im.Scale("images/bg kitchen.webp", 1920,1080)

# Define cutscene images, thumbnails and set flags
image merchant_cutscene_1 = im.Scale("images/merchant/merchant_cutscene_1.webp",1920,1080)
default persistent.merchant_cutscene_1_unlocked = False
image merchant_cutscene_2 = im.Scale("images/merchant/merchant_cutscene_2.webp",1920,1080)
default persistent.merchant_cutscene_2_unlocked = False
image merchant_cutscene_3a = im.Scale("images/merchant/merchant_cutscene_3a.webp",1920,1080)
image merchant_cutscene_3b = im.Scale("images/merchant/merchant_cutscene_3b.webp",1920,1080)
image musician_cutscene_11 = im.Scale("images/musician/musician_cutscene_11.webp",1920,1080)
image musician_cutscene_12 = im.Scale("images/musician/musician_cutscene_12.webp",1920,1080)
default persistent.musician_cutscene_1_unlocked = False
image musician_cutscene_2 = im.Scale("images/musician/musician_cutscene_2.webp",1920,1080)
default persistent.musician_cutscene_2_unlocked = False
image musician_cutscene_3 = im.Scale("images/musician/musician_cutscene_3.png",1920,1080)
image musician_cutscene_3a = im.Scale("images/musician/musician_cutscene_3a.webp",1920,1080)
image musician_cutscene_3b = im.Scale("images/musician/musician_cutscene_3b.webp",1920,1080)
image kirako_cutscene = im.Scale("images/kirako/kirako_cutscene.webp",1920,1080)
image doctor_cutscene_2 = im.Scale("images/doctor/doctor_cutscene_2.webp",1920,1080)
image doctor_cutscene_3 = im.Scale("images/doctor/doctor_cutscene_3.webp",1920,1080)

# Define assets used in scenes
image fans = im.Scale("images/musician/fans.webp",1920,1080)
image fans_less = im.Scale("images/musician/fans_less.webp",1920,1080)

# Set the number of days in the game
default dayofweek = "Monday"
default dayofweeknumber = 1
# Her last day is Wednesday the 31st (circled on gui/calendar_grid.png).
# totaldays counts down to it. calendar_today() gives today's date.
define LAST_DAY = 31
# Hideo's concert at the cafe: the evening before
define CONCERT_DAY = LAST_DAY - 1
default totaldays = LAST_DAY - 1

# Set day cycle
default timeslot = 2
default timeofday = "Morning"

# Set the stat values in the game
default money = 0
default strength = 0
default charisma = 0

# Transforms for double vision effect
transform atl_dizzy(x=0.5, y=1.0, xa=0.5, ya=1.0, a=1.0, t=0.4, z=1.05):
    alpha 1.0 rotate 0.0 zoom 1.0
    xpos x ypos y
    xanchor xa yanchor ya
    transform_anchor True
    choice:
        parallel:
            ease t rotate a
        parallel:
            linear t alpha 0.5 zoom z blur 5.0
        ease t xalign 0.55 rotate -a
    choice:
        parallel:
            ease t rotate -a
        parallel:
            linear t alpha 0.5 zoom z blur 5.0
        ease t xalign 0.45 rotate a 
    linear t rotate 0.0 alpha 0 zoom 1.0 xalign 0.5

# Hideo's note for a good choice: it starts in a glowing, too bright blue, then
# settles into his own blue. The calendar and notebook keep the plain note.
image musician_note_bright = Transform("musician_note", matrixcolor=ColorizeMatrix("#0040ff", "#ffffff"))
image musician_note_flash = Fixed(
    At(Transform("musician_note_bright", blur=16), note_fade), "musician_note",
    At("musician_note_bright", note_fade), xysize=(180, 220))

transform note_fade:
    alpha 1.0
    pause 1.2
    ease 1.0 alpha 0.0

# A good choice: a small sign floats up beside him and fades away.
# x, y = where it starts, size = how big, wait = seconds before it appears
transform note_rise(x, y, size=0.8, wait=0.0):
    anchor (0.5, 0.5) xpos x ypos y zoom size alpha 0.0
    pause wait
    parallel:
        easein 2.8 ypos (y - 170)
    parallel:
        ease 0.3 alpha 1.0
        pause 1.6
        ease 0.9 alpha 0.0
    parallel:
        ease 0.7 rotate 8
        ease 0.8 rotate -6
        ease 0.7 rotate 0

# Same idea for Yujiro: a seal is pressed down, stays a moment, then fades away.
# It starts in a bright, glowing red and settles into his usual red.
image merchant_seal_bright = Transform("merchant_seal", matrixcolor=ColorizeMatrix("#ff0018", "#ffffff"))
image merchant_seal_flash = Fixed(
    At(Transform("merchant_seal_bright", blur=16), note_fade), "merchant_seal",
    At("merchant_seal_bright", note_fade), xysize=(220, 220))

transform seal_press(x, y, size=1.0):
    anchor (0.5, 0.5) xpos x ypos y rotate -6 zoom (size * 1.7) alpha 0.0
    easeout 0.18 zoom (size * 0.94) alpha 1.0
    ease 0.1 zoom size
    pause 2.2
    ease 0.9 alpha 0.0

# Haptics (Android only)
define persistent.haptics_enabled = True

# The game starts here.

label start:

    # Enable camera
    camera:
        perspective True
    
    # Jump to opening sequence
    $ day_display = False
    jump opening_sequence
    


# This ends the game.
return


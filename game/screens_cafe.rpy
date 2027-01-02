## Drag and Drop screen  ###############################################################
## This screen is for the drag and drop game

default shift_tips = 0      # tips earned this shift (added to money in the labels after the game)

# These are set at the start of every round by setup_cafe_round()
default dish_home = [0.0, 0.5, 1.0]     # where each dish on the menu sits on the counter
default order_group = 0                 # which group is ordering now (0, 1 or 2)
default orders = {}                     # seat -> dish, for customers still waiting
default order_words = {}                # seat -> how they ask for it
default served_plates = {}              # seat -> dish, for customers already served
default order_shown = {}                # seat -> name of the order text on screen
default cafe_game_done = False
default cafe_hint = None                # the first order this shift, for the hand: (seat, dish, seconds until it's said)

define TIP_MIN = 2          # smallest tip for serving the right dish
define TIP_MAX = 3          # biggest tip for serving the right dish
define TIP_PENALTY = 2      # tip lost for taking a dish to the wrong customer
define TIP_FANS_FIRST = 6   # extra tips the first time Hideo's fans find the cafe
define TIP_FANS_MIN = 2     # extra tips on later days when his fans are in
define TIP_FANS_MAX = 3

# Customers order in groups, in the same order the customer images are added:
# seats 0-2 are always there, 3-4 when it's busy, 5-6 for a full house
define ORDER_GROUPS = [[0, 1, 2], [3, 4], [5, 6]]

# Middle of each customer's head (x), on the 1920 screen
define SEAT_X = [355, 822, 1612, 562, 1210, 1122, 1388]
# Where each customer's plate goes: middle of the plate (x), bottom of the plate (y)
define PLATE_POS = [(362, 662), (915, 640), (1622, 662), (482, 640), (1062, 640), (985, 614), (1505, 640)]
define PLATE_SIZE = (150, 74)
define ORDER_Y = 350            # bottom of the order and feedback text
define SEAT_REACH = 230         # how far to the side of a customer still counts as serving them
define COUNTER_Y = 800          # a dish let go below this goes back to the counter

define ORDER_WORDS = [" please.", ", thank you.", " for me."]
define RIGHT_LINES = ["Thank you!", "Looks lovely.", "Just what I wanted."]
define WRONG_LINES = ["Hm? This isn't mine.", "I didn't order this...", "That's not mine, I think."]

define ORDER_COLOR = "#3b2a1a"     # dark brown for customer orders

transform order_pop(delay):
    # Same rise-and-fade as the feedback, but waits 'delay' seconds first
    alpha 0.0 yoffset 20
    pause delay
    easein 0.4 alpha 1.0 yoffset 0
    pause 1.6
    easeout 1.0 alpha 0.0 yoffset -20

transform feedback_pop:
    alpha 0.0 yoffset 20
    easein 0.2 alpha 1.0 yoffset 0
    pause 0.9
    easeout 0.4 alpha 0.0 yoffset -20

init python:

    def setup_cafe_round():
        # Call this ONCE, right before the cafe_game screen is shown.
        global dish_home, order_group, orders, order_words, served_plates, order_shown, shift_tips, cafe_game_done, cafe_hint

        dish_home = [0.0, 0.5, 1.0]
        renpy.random.shuffle(dish_home)
        order_group = 0
        orders = {}
        order_words = {}
        served_plates = {}
        order_shown = {}
        shift_tips = 0
        cafe_game_done = False
        cafe_hint = None

    def serve_hint():
        # Where the hint's hand starts and ends: from the first dish ordered
        # to the customer who asked for it
        if cafe_hint is None or cafe_hint[0] not in orders:
            return None
        seat, dish, wait = cafe_hint
        i = cafe_menu.index(dish)
        return (int(dish_home[i] * (1920 - 640)) + 320, 920, SEAT_X[seat], 480)

    def start_order_group():
        # The next group of customers decide what they want, then say it one by one
        global cafe_hint
        seats = ORDER_GROUPS[order_group]
        dishes = list(cafe_menu)
        renpy.random.shuffle(dishes)
        words = list(ORDER_WORDS)
        renpy.random.shuffle(words)

        if tutorial_mode:
            # Kirako leaves at about 4.5s, so start after that and space them out.
            delays = [5.0, 6.5, 8.0]
        elif order_group == 0:
            delays = [1.0, 2.0, 3.0]
        else:
            delays = [1.0, 2.0]     # after the last group's "Thank you!"
        renpy.random.shuffle(delays)

        for i, seat in enumerate(seats):
            orders[seat] = dishes[i]
            order_words[seat] = words[i]
            show_order(seat, delays[i])

        if order_group == 0:
            first = delays.index(min(delays))
            cafe_hint = (seats[first], dishes[first], delays[first])

    def show_order(seat, delay=0.0):
        hide_order(seat)
        # A new name each time, so the text always starts from the beginning
        tag = "cafe_order_" + str(seat) + "_" + str(renpy.random.randint(0, 999999))
        order_shown[seat] = tag
        renpy.show_screen("cafe_order", orders[seat] + order_words[seat], delay, SEAT_X[seat],
            250 if seat in ORDER_GROUPS[2] else 350, tag, _tag=tag)

    def hide_order(seat):
        if seat in order_shown:
            renpy.hide_screen(order_shown.pop(seat))

    def send_dish_home(dish):
        # Slide a dish back to where it started at the bottom of the screen.
        i = cafe_menu.index(dish.drag_name)
        home_x = int(dish_home[i] * (1920 - 640))
        home_y = 1080 - 315
        dish.snap(home_x, home_y, 0.2)

    def show_feedback(seat, line, tip_text, color):
        tag = "cafe_feedback_" + str(seat)
        renpy.show_screen("cafe_feedback", line, tip_text, color, SEAT_X[seat], tag, _tag=tag)

    def seat_under(dish):
        # The waiting customer closest to the middle of the dish, or None
        x = dish.x + 320
        y = dish.y + 157
        if y > COUNTER_Y or not orders:
            return None
        seat = min(orders, key=lambda s: abs(SEAT_X[s] - x))
        return seat if abs(SEAT_X[seat] - x) <= SEAT_REACH else None

    def dish_dropped(drags, drop):
        global shift_tips, order_group, cafe_game_done
        dish = drags[0]
        seat = seat_under(dish)

        # The dish always goes back to the counter, so it can be served again
        send_dish_home(dish)

        # Let go over empty space: no penalty
        if seat is None:
            return

        hide_order(seat)

        if orders[seat] == dish.drag_name:
            # Right customer: she knows how to serve now, so the hint's hand goes away
            mark_explored("serve")
            served_plates[seat] = orders.pop(seat)
            tip = renpy.random.randint(TIP_MIN, TIP_MAX)
            shift_tips += tip
            show_feedback(seat, renpy.random.choice(RIGHT_LINES), "+" + str(tip), "#2e7d32")

            if not orders:
                if sum(len(g) for g in ORDER_GROUPS[:order_group + 1]) < cafe_customers:
                    order_group += 1
                    start_order_group()
                else:
                    # Shift finished: tips can't end below zero, so money never goes down
                    shift_tips = max(0, shift_tips)
                    cafe_game_done = True

        else:
            # Wrong customer: they repeat their order after complaining
            shift_tips -= TIP_PENALTY
            show_feedback(seat, renpy.random.choice(WRONG_LINES), "-" + str(TIP_PENALTY), "#990000")
            show_order(seat, 1.5)

        # Redraw the screen so the tip counter and end-of-round timer update
        renpy.restart_interaction()

    def draw_plates(st, at):
        # Small plates in front of everyone who's been served
        w, h = PLATE_SIZE
        plates = [
            Transform(im.Scale("images/cafe/" + served_plates[s] + ".webp", w, h),
                pos=PLATE_POS[s], anchor=(0.5, 1.0))
            for s in sorted(served_plates, key=lambda s: PLATE_POS[s][1])
        ]
        return Fixed(*plates, xysize=(1920, 1080)), None

# Used in the serving game and in the scenes after a shift
image cafe_plates = DynamicDisplayable(draw_plates)

## What a customer wants, in the same text style as the feedback.
screen cafe_order(line, delay, x, width, tag):

    zorder 3

    text line:
        at order_pop(delay)
        xpos x
        xanchor 0.5
        ypos ORDER_Y
        yanchor 1.0
        xmaximum width
        textalign 0.5 size 40 color ORDER_COLOR outlines [(3, "#ffffff", 0, 0)]

    timer delay + 3.2 action Hide(tag)

screen cafe_feedback(line, tip_text, color, x, tag):

    zorder 3

    vbox:
        at feedback_pop
        xpos x
        xanchor 0.5
        ypos ORDER_Y
        yanchor 1.0
        spacing 4
        text line size 40 color color xalign 0.5 outlines [(3, "#ffffff", 0, 0)]
        if tip_text:
            text tip_text size 52 color color xalign 0.5 bold True outlines [(3, "#ffffff", 0, 0)]

    timer 1.5 action Hide(tag)

screen cafe_menu:

    zorder 2
    modal True

    # Render background
    add "bg caferight"

    if tutorial_mode == True:

        # Kirako appears
        image "images/kirako/kirako happy.webp" at transform:
            xpos -0.05 ypos 0.0 zoom 0.5
        
        # Display table
        image im.Scale("images/cafe/table_right.webp",1920,1080)

    # Show menu image
    image "images/cafe/cafemenu.webp" at transform:
        xpos 0.30 zoom 0.5

    if tutorial_mode == True:

        # Cue Kirako's instructions after she appears
        image "images/speech.webp" xalign 0.20 yalign 0.5 zoom 0.5 at transform:
            alpha 0.0 yzoom -1.0 xzoom -1.0
            pause 0.6
            alpha 1.0
        hbox:
            xalign 0.21
            yalign 0.525
            box_wrap True
            xmaximum 370
            text "Choose three items for today's menu." textalign 0.5 yalign 0.5 size 40 at transform:
                alpha 0.0
                pause 0.6
                alpha 1.0

    vbox:
        xpos 900
        ypos 0.4
        # Two dishes per row
        for i in range(0, len(unlocked_menu), 2):
            hbox:
                for item in unlocked_menu[i:i+2]:
                    textbutton item.title():
                        action If(
                            item in cafe_menu,
                            true=Function(cafe_menu.remove, item),
                            false=Function(cafe_menu.append, item)
                        )
                        sensitive (item in cafe_menu or len(cafe_menu) < 3)
                        selected (item in cafe_menu)
                        xsize 340
                        text_font "Staatliches-Regular.ttf"
                        text_size 72
                        text_selected_color "#990000"

        textbutton "Confirm":
            action [Hide("cafe_menu"), Jump("cafe_game")]
            sensitive (len(cafe_menu) == 3)
            text_font "Staatliches-Regular.ttf"
            text_size 100
            text_xalign 0.5
            xpos 98
            xminimum 400
            yminimum 80
            top_margin 20

    use back_button(always=True)

screen cafe_game:

    zorder 2
    modal True

    # Render background
    add "bg caferight"

    if tutorial_mode == True:

        # Kirako appears
        image "images/kirako/kirako happy.webp" at transform:
            xpos -0.05 ypos 0.0 zoom 0.5
            pause 4.0
            easeout 0.5 xpos -1.0
        
        # Display table
        image im.Scale("images/cafe/table_right.webp",1920,1080)

        # Cue Kirako's instructions after she appears
        image "images/speech.webp" xalign 0.20 yalign 0.5 zoom 0.5 at transform:
            alpha 0.0 yzoom -1.0 xzoom -1.0
            pause 0.6
            alpha 1.0
            pause 3.5
            alpha 0.0
        hbox:
            xalign 0.21
            yalign 0.525
            box_wrap True
            xmaximum 370
            text "Please bring the food to the right customer!" textalign 0.5 yalign 0.5 size 40 at transform:
                alpha 0.0
                pause 0.6
                alpha 1.0
                pause 3.5
                alpha 0.0

    # Tip counter
    text "Tips: [shift_tips]" xalign 0.97 yalign 0.03 size 56 font "Staatliches-Regular.ttf" outlines [(3, "#ffffff", 0, 0)] color "#000000"
    
    # Plates already served
    add "cafe_plates"

    # The three dishes on the counter, in random order
    draggroup:
        for i, item in enumerate(cafe_menu):
            drag:
                align (dish_home[i], 1.0)
                drag_name item
                drag_raise True
                droppable False
                dragged dish_dropped
                image im.Scale("images/cafe/" + item + ".webp", 640, 315)

    # The hand that shows how to serve. It waits for the first order to be said,
    # and stays until the player has served someone once.
    if cafe_hint:
        use drag_hint(serve_hint(), "serve", cafe_hint[2] + 0.8)

    # Goes back to choosing the menu. It goes away once someone has been served,
    # so a tap by mistake can't undo the shift.
    if not served_plates:
        use back_button(always=True)

    # Everyone's served: wait a moment so the last "Thank you!" is visible, then move on
    if cafe_game_done:
        timer 1.5 action Jump("re_explain_cafegame" if tutorial_mode else "after_work_cafe")

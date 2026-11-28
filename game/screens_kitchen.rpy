## Kitchen screen ###############################################################
## Naomi drags ingredients from the shelves into the pot to find new dishes.

define KITCHEN_DEBUG = True   # set to False before release

# ---- Shelves (left and right sides of the screen) ----
define ITEM_SIZE = 120                      # size of ingredients inside the pot

# Where each ingredient is painted on kitchen_bg.png: (x, y, width, height)
define COUNTER = {
    # Left shelf
    "Beef":         (60, 70, 120, 120),
    "Pork":         (60, 210, 120, 120),
    "Chicken":      (60, 350, 120, 120),
    "Egg":          (60, 490, 120, 120),
    "Butter":       (60, 630, 120, 120),
    "Onion":        (60, 770, 120, 120),
    "Soy Sauce":       (60, 910, 120, 120),
    # Right shelf
    "Potato":       (1740, 70, 120, 120),
    "Carrot":       (1740, 210, 120, 120),
    "Rice":         (1740, 350, 120, 120),
    "Breadcrumbs":  (1740, 490, 120, 120),
    "Curry Powder": (1740, 630, 120, 120),
    "Ketchup":      (1740, 770, 120, 120),
    }

# ---- Pot (middle of the screen) ----
define POT_X = 760
define POT_Y = 380
define POT_SIZE = (400, 400)
define POT_MAX = 5                          # the most any recipe needs (curry, omurice)

# Where ingredients sit inside the pot, in the order they go in
# (offset from the pot's top-left corner)
define POT_SLOTS = [(140, 70), (60, 110), (220, 110), (100, 30), (190, 30)]

transform plop:
    yoffset -120 alpha 0.0
    easein 0.25 yoffset 0 alpha 1.0
    easeout 0.08 yoffset 6
    easein 0.08 yoffset 0
    block:
        ease 1.2 yoffset -3
        ease 1.2 yoffset 0
        repeat

transform dish_rise:
    yoffset 150 alpha 0.0 zoom 0.6
    easein 0.6 yoffset 0 alpha 1.0 zoom 1.0

init python:

    def ingredient_pickup(drags):
        # Picked up: show the cutout so it looks like it lifts off the shelf
        d = drags[0]
        x, y, w, h = COUNTER[d.drag_name]
        d.set_child(im.Scale("images/kitchen/" + d.drag_name + ".png", w, h))

    def ingredient_dropped(drags, drop):
        item = drags[0]
        name = item.drag_name
        if drop is not None and drop.drag_name == "pot" and name not in pot and len(pot) < POT_MAX:
            pot.append(name)
        # Jump straight home and go invisible again, whether it went in the pot or not
        x, y, w, h = COUNTER[name]
        item.snap(x, y)
        item.set_child(Null(w, h))
        renpy.restart_interaction()

    def empty_pot():
        del pot[:]

    def try_recipe():
        # Returns the dish name if it unlocks, "not_yet" if the story isn't there,
        # "known" if already unlocked, or None if nothing matches
        for dish, r in recipes.items():
            if sorted(pot) == sorted(r["ingredients"]):
                if dish in unlocked_menu:
                    return "known"
                if not flag(r["needs"]):
                    return "not_yet"
                unlocked_menu.append(dish)
                all_menu[dish] = True
                return dish
        return None

    def ready_dishes():
        # Dishes the story has opened up but Naomi hasn't made yet
        return [d for d, r in recipes.items() if flag(r["needs"]) and d not in unlocked_menu]

    def kitchen_open():
        return len(ready_dishes()) > 0

    def correct_in_pot(dish):
        # Ingredients in the pot that belong to this dish, in the order they went in
        return [n for n in pot if n in recipes[dish]["ingredients"]]


## Recipe card: the dish as a dark outline, plus one slot per ingredient.
## Slots fill in as the right ingredients go into the pot.
screen recipe_card(dish):
    $ found = correct_in_pot(dish)
    frame:
        padding (24, 16)
        vbox:
            spacing 10
            add im.Scale("images/cafe/" + dish + ".png", 240, 118) matrixcolor BrightnessMatrix(-1.0) xalign 0.5
            hbox:
                spacing 10
                xalign 0.5
                for i in range(len(recipes[dish]["ingredients"])):
                    if i < len(found):
                        add im.Scale("images/kitchen/" + found[i] + ".png", 60, 60)
                    else:
                        fixed:
                            xysize (60, 60)
                            add Solid("#00000022")
                            text "?" size 36 color ORDER_COLOR xalign 0.5 yalign 0.5


screen kitchen():
    modal True
    image im.Scale("images/bg kitchen.jpg",1920,1080)

    # Pot contents (drawn between the painted pot back and the pot front)
    for i, name in enumerate(pot):
        image im.Scale("images/kitchen/" + name + ".png", ITEM_SIZE, ITEM_SIZE):
            xpos POT_X + POT_SLOTS[i][0]
            ypos POT_Y + POT_SLOTS[i][1]
            matrixcolor BrightnessMatrix(-0.1)
            at plop
    image "images/kitchen/pot_front.png" xpos POT_X ypos POT_Y

    # Recipe card(s) for whatever the story has opened up, top middle
    hbox:
        xalign 0.5 ypos 40 spacing 30
        for dish in ready_dishes():
            use recipe_card(dish)

    draggroup:
        # Invisible drop target the same size as the pot
        drag:
            drag_name "pot"
            draggable False
            xpos POT_X ypos POT_Y
            add Null(POT_SIZE[0], POT_SIZE[1])

        # Invisible grab boxes over the painted shelf items
        for name in COUNTER:
            drag:
                drag_name name
                droppable False
                drag_raise True
                draggable (name not in pot)
                dragging ingredient_pickup
                dragged ingredient_dropped
                xpos COUNTER[name][0] ypos COUNTER[name][1]
                add Null(COUNTER[name][2], COUNTER[name][3])

    hbox:
        xalign 0.5 ypos 820 spacing 60
        textbutton "Empty pot" action Function(empty_pot) sensitive bool(pot)
        textbutton "Cook" action Return("cook") sensitive bool(pot)
        textbutton "Leave" action Return("leave")

    if KITCHEN_DEBUG:
        for name in COUNTER:
            use debug_box(COUNTER[name][0], COUNTER[name][1], COUNTER[name][2], COUNTER[name][3], name)
        use debug_box(POT_X, POT_Y, POT_SIZE[0], POT_SIZE[1], "pot", "#2e7dff")


screen dish_reveal(dish):
    image im.Scale("images/bg kitchen.jpg",1920,1080)
    image "images/kitchen/pot_front.png" xpos POT_X ypos POT_Y
    image im.Scale("images/cafe/" + dish + ".png", 480, 236):
        xpos POT_X - 40 ypos POT_Y - 200
        at dish_rise


screen debug_box(x, y, w, h, label, color="#ff3b3b"):
    fixed:
        xpos x ypos y xysize (w, h)
        add Solid(color + "33")                      # faint fill
        add Solid(color) xysize (w, 3)               # top
        add Solid(color) xysize (w, 3) yalign 1.0    # bottom
        add Solid(color) xysize (3, h)               # left
        add Solid(color) xysize (3, h) xalign 1.0    # right
        text label size 22 color color outlines [(2, "#ffffff", 0, 0)] xpos 6 ypos 4

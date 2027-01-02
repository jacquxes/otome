## Kitchen screen ###############################################################
## Naomi drags ingredients from the shelves into the pot to find new dishes.

define KITCHEN_DEBUG = False   # set to False before release

# ---- Shelves (left and right sides of the screen) ----
define ITEM_SIZE = 240                      # size of ingredients inside the bowl
define HINT_SLOT = 110                      # size of each ingredient slot on the hint card

# Where each ingredient is painted on bg kitchen.png: (x, y, width, height)
define COUNTER = {
    # Top-left shelves
    "Curry Powder": (125, 45, 150, 175),
    "Ketchup":      (50, 240, 140, 295),
    "Soy Sauce":    (200, 225, 135, 305),
    # Bottom left
    "Carrot":       (0, 610, 330, 250),
    "Potato":       (330, 638, 315, 150),
    "Onion":        (45, 860, 320, 220),
    "Butter":       (385, 895, 275, 125),
    # Right side
    "Egg":          (1288, 670, 215, 170),
    "Breadcrumbs":  (1518, 628, 160, 182),
    "Rice":         (1678, 535, 242, 265),
    "Chicken":      (1300, 860, 190, 145),
    "Pork":         (1498, 850, 155, 135),
    "Beef":         (1655, 812, 205, 135),
    }

# ---- Pot (middle of the screen) ----
define POT_X = 718
define POT_Y = 717
define POT_ZOOM = 0.5                       # pot_back/pot_front are 971x500, shown at half size
define POT_SIZE = (486, 250)                # 971x500 times POT_ZOOM
define POT_MAX = 5                          # the most any recipe needs (curry, omurice)

# Where ingredients sit inside the bowl, in the order they go in.
# These are CENTRE points, measured from the bowl's top-left corner.
# Earlier ones sit at the back, later ones in front.
define POT_SLOTS = [(243, 10), (140, 25), (346, 25), (195, 55), (291, 55)]

transform plop:
    yoffset -120 alpha 0.0
    easein 0.25 yoffset 0 alpha 1.0
    easeout 0.08 yoffset 6
    easein 0.08 yoffset 0

# The finished dish fades in where the bowl was, with a small swell
transform dish_appear:
    xanchor 0.5 yanchor 0.889              # bottom-centre of the dish on the plate
    xpos POT_X + POT_SIZE[0] // 2
    ypos POT_Y + 246                       # bottom of the bowl
    alpha 0.0 zoom 0.9
    easein 0.5 alpha 1.0 zoom 1.0

default kitchen_label = None      # ingredient whose name is showing
default kitchen_holding = None    # ingredient being dragged right now

init python:

    def label_off():
        # Mouse left an ingredient: hide its name, unless the player is holding one
        if not store.kitchen_holding:
            store.kitchen_label = None

    def ingredient_pickup(drags):
        # Picked up: show the cutout so it looks like it lifts off the shelf
        d = drags[0]
        store.kitchen_holding = d.drag_name
        store.kitchen_label = d.drag_name
        x, y, w, h = COUNTER[d.drag_name]
        # Square cutout as big as the longer side, centred on the painted item,
        # so tall bottles and wide meats don't get squashed
        s = max(w, h)
        d.set_child(Transform("images/kitchen/" + d.drag_name + ".webp",
            fit="contain", xysize=(s, s),
            xoffset=(w - s) // 2, yoffset=(h - s) // 2))

    def ingredient_dropped(drags, drop):
        item = drags[0]
        name = item.drag_name
        if drop is not None and drop.drag_name == "pot" and name not in pot and len(pot) < POT_MAX:
            pot.append(name)
            mark_explored("cook")
        # Jump straight home and go invisible again, whether it went in the pot or not
        x, y, w, h = COUNTER[name]
        item.snap(x, y)
        item.set_child(Null(w, h))
        store.kitchen_holding = None
        store.kitchen_label = None
        renpy.restart_interaction()

    def empty_pot():
        del pot[:]

    def try_recipe():
        # Returns the dish name if it unlocks, "not_yet" if the story isn't there,
        # "known" if already unlocked, "sold" if the recipe was sold (recipe_sold),
        # or None if nothing matches
        for dish, r in recipes.items():
            if sorted(pot) == sorted(r["ingredients"]):
                if dish in unlocked_menu:
                    return "known"
                if recipe_sold(dish):
                    return "sold"
                if not flag(r["needs"]):
                    return "not_yet"
                unlocked_menu.append(dish)
                all_menu[dish] = True
                change_cafe_health(CAFE_NEW_DISH)
                return dish
        return None

    def ready_dishes():
        # Dishes the story has opened up but Naomi hasn't made yet
        return [d for d, r in recipes.items() if flag(r["needs"]) and d not in unlocked_menu and not recipe_sold(d)]

    def kitchen_open():
        return len(ready_dishes()) > 0

    def cook_hint():
        # Where the hint's hand starts and ends: from the dish's first ingredient
        # (the obvious one, like the beef for the steak) into the bowl
        dishes = ready_dishes()
        if not dishes:
            return None
        x, y, w, h = COUNTER[recipes[dishes[0]]["ingredients"][0]]
        return (x + w // 2, y + h // 2, POT_X + POT_SIZE[0] // 2, POT_Y + 60)

    def correct_in_pot(dish):
        # Ingredients in the pot that belong to this dish, in the order they went in
        return [n for n in pot if n in recipes[dish]["ingredients"]]


## Recipe card: Naomi's hint for the dish, plus one slot per ingredient.
## Slots fill in as the right ingredients go into the pot.
## The hint text lives in recipes (script.rpy) under "hint".
screen recipe_card(dish):
    $ found = correct_in_pot(dish)
    frame:
        background Solid("#1e1a1680")       # dark, half see-through, no outline
        padding (36, 22)
        xmaximum 700
        vbox:
            spacing 16
            text recipes[dish].get("hint", ""):
                size 36 color "#f0e3ca" xalign 0.5 textalign 0.5
            hbox:
                spacing 10
                xalign 0.5
                for i in range(len(recipes[dish]["ingredients"])):
                    if i < len(found):
                        add im.Scale("images/kitchen/" + found[i] + ".webp", HINT_SLOT, HINT_SLOT)
                    else:
                        fixed:
                            xysize (HINT_SLOT, HINT_SLOT)
                            add Solid("#f0e3ca22")
                            text "?" size 56 color "#f0e3ca" xalign 0.5 yalign 0.5


screen kitchen(first_visit=False):
    modal True
    image im.Scale("images/bg kitchen.webp",1920,1080)
    image "images/kitchen/pot_back.webp" xpos POT_X ypos POT_Y zoom POT_ZOOM

    # Pot contents (drawn between the painted pot back and the pot front)
    for i, name in enumerate(pot):
        image im.Scale("images/kitchen/" + name + ".webp", ITEM_SIZE, ITEM_SIZE):
            xanchor 0.5 yanchor 0.5
            xpos POT_X + POT_SLOTS[i][0]
            ypos POT_Y + POT_SLOTS[i][1]
            at plop
    image "images/kitchen/pot_front.webp" xpos POT_X ypos POT_Y zoom POT_ZOOM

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
                hovered SetVariable("kitchen_label", name)
                unhovered Function(label_off)
                xpos COUNTER[name][0] ypos COUNTER[name][1]
                add Null(COUNTER[name][2], COUNTER[name][3])

    # Ingredient names: all of them briefly on the first visit,
    # then only the one the player is hovering over or holding
    if first_visit:
        for name in COUNTER:
            use ingredient_label(name, intro=True)
    if kitchen_label:
        use ingredient_label(kitchen_label)

    # The hand that shows how to cook, until the player has put something in the
    # bowl once. On the first visit it waits for the names to fade.
    use drag_hint(cook_hint(), "cook", 3.0 if first_visit else 0.5)

    # Empty and Cook sit just under the bowl
    hbox:
        style_prefix "kitchen"
        xcenter POT_X + POT_SIZE[0] // 2
        ypos POT_Y + POT_SIZE[1] + 5
        spacing 30
        textbutton "Empty" action Function(empty_pot) sensitive bool(pot)
        textbutton "Cook" action Return("cook") sensitive bool(pot)

    # Leave, top right corner
    textbutton "Leave":
        style "kitchen_button"
        text_style "kitchen_button_text"
        action Return("leave")
        xalign 0.98 yalign 0.03

    if KITCHEN_DEBUG:
        for name in COUNTER:
            use debug_box(COUNTER[name][0], COUNTER[name][1], COUNTER[name][2], COUNTER[name][3], name)
        use debug_box(POT_X, POT_Y, POT_SIZE[0], POT_SIZE[1], "pot", "#2e7dff")


## The empty bowl on its own, shown during Naomi's cooking lines
image kitchen_bowl = Transform("images/kitchen/pot_back.webp", zoom=POT_ZOOM)

transform bowl_spot:
    xanchor 0 yanchor 0
    xpos POT_X ypos POT_Y

## Ingredient name label: a small strip along the bottom edge of the item's grab box
transform label_in:
    alpha 0.0
    linear 0.15 alpha 1.0

transform label_intro:
    alpha 0.0
    linear 0.3 alpha 1.0
    pause 2.0
    linear 0.6 alpha 0.0

screen ingredient_label(name, intro=False):
    frame:
        at (label_intro if intro else label_in)
        background Solid("#1e1a16b3")
        padding (14, 4)
        xcenter COUNTER[name][0] + COUNTER[name][2] // 2
        yanchor 1.0
        ypos COUNTER[name][1] + COUNTER[name][3] - 6
        text name size 28 color "#f0e3ca"

## Kitchen buttons
style kitchen_button:
    background Solid("#3d4054e6")
    hover_background Solid("#56607ae6")
    insensitive_background Solid("#3d405477")
    padding (40, 12)
    xminimum 220

style kitchen_button_text:
    font "Staatliches-Regular.ttf"
    size 56
    xalign 0.5
    color "#f0e3ca"
    hover_color "#ffffff"
    insensitive_color "#f0e3ca66"


screen dish_reveal(dish):
    image im.Scale("images/bg kitchen.webp",1920,1080)
    # The bowl is gone: the finished dish sits in its place
    image im.Scale("images/cafe/" + dish + ".webp", 640, 315) at dish_appear


screen debug_box(x, y, w, h, label, color="#ff3b3b"):
    fixed:
        xpos x ypos y xysize (w, h)
        add Solid(color + "33")                      # faint fill
        add Solid(color) xysize (w, 3)               # top
        add Solid(color) xysize (w, 3) yalign 1.0    # bottom
        add Solid(color) xysize (3, h)               # left
        add Solid(color) xysize (3, h) xalign 1.0    # right
        text label size 22 color color outlines [(2, "#ffffff", 0, 0)] xpos 6 ypos 4

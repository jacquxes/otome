define SHELF_Y = 820

init python:

    def shelf_x(i):
        return 80 + i * 300

    def ingredient_dropped(drags, drop):
        item = drags[0]
        # Dropped on the pot: add it once
        if drop is not None and drop.drag_name == "pot" and item.drag_name not in pot:
            pot.append(item.drag_name)
        # Always slide back to the shelf, so the shelf never gets messy
        item.snap(shelf_x(KITCHEN_SHELF.index(item.drag_name)), SHELF_Y, 0.2)
        renpy.restart_interaction()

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

    def kitchen_open():
        # True if at least one recipe is ready to be found
        for dish, r in recipes.items():
            if flag(r["needs"]) and dish not in unlocked_menu:
                return True
        return False

screen kitchen():
    modal True
    image im.Scale("images/cafe/caferight.png", 1920, 1080)

    draggroup:
        drag:
            drag_name "pot"
            draggable False
            xpos 760 ypos 250
            image "images/kitchen/pot.png"

        for i, name in enumerate(KITCHEN_SHELF):
            drag:
                drag_name name
                droppable False
                drag_raise True
                dragged ingredient_dropped
                xpos shelf_x(i) ypos SHELF_Y
                image im.Scale("images/kitchen/" + name + ".png", 200, 200)

    text ("In the pot: " + ", ".join(pot) if pot else "The pot is empty."):
        xalign 0.5 ypos 0.12 size 40 color ORDER_COLOR

    hbox:
        xalign 0.5 ypos 0.62 spacing 60
        textbutton "Empty pot" action SetVariable("pot", []) sensitive bool(pot)
        textbutton "Cook" action Return("cook") sensitive bool(pot)
        textbutton "Leave" action Return("leave")
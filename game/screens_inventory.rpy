screen inventory():

    zorder 5
    on "show" action Function(mark_bag_seen)
    dismiss action Hide("inventory")

    frame:
        xalign 0.5 yalign 0.5
        xsize 500 ysize 400
        modal True
        image "images/menu/suitcase.webp" zoom 0.5 xalign 0.5 yalign 0.5
        hbox:
            xalign 0.5 yalign 0.5
            for item in inventory:
                imagebutton xalign 0.5:
                    idle im.FactorScale("images/inventory/"+item+".webp",0.2,0.2)
                    hover im.FactorScale(im.MatrixColor("images/inventory/"+item+".webp",im.matrix.brightness(0.2)),0.2,0.2)
                    # The map and the key can be looked at. Everything else shows its description
                    action (Show("bag_map") if item == "map" else Show("key_look") if item == "key_front"
                        else Function(renpy.notify, inventory[item][0]))
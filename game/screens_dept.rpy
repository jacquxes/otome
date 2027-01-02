
## Shop words ##################################################################
## What the shop staff and the shrine maiden say at the counter, in a speech
## bubble. "Buy" and "Don't buy" sit right under it, so they don't cover the
## things for sale. The bubble grows with the words; its tail stays at the bottom.
##
##   menu (screen="shop_choice"):          -> at the store
##   menu (screen="shrine_choice"):        -> at the shrine

define SHOP_AREA = (120, 170, 640, 260)         # x, y, width, height for the bubble
define SHRINE_AREA = (735, 200, 560, 220)

screen shop_words(line, area=SHOP_AREA):
    fixed:
        area area
        frame:
            style "shop_bubble"
            text line style "shop_words"

# For the characters staff_counter and miko_counter (script.rpy)
screen shop_say(who, what, area=SHOP_AREA):
    zorder 2
    fixed:
        area area
        frame:
            style "shop_bubble"
            text what id "what" style "shop_words"

screen shop_choice(items, area=SHOP_AREA):
    zorder 2
    hbox:
        style_prefix "kitchen"
        xpos area[0] + area[2] // 2 xanchor 0.5
        ypos area[1] + area[3] + 20
        spacing 30
        # "Buy" comes first in the script, but goes on the right
        for i in reversed(items):
            textbutton i.caption.rstrip(".") action i.action

screen shrine_choice(items):
    use shop_choice(items, SHRINE_AREA)

style shop_bubble is default:
    align (0.5, 1.0)
    background Transform(bubble.frame, xzoom=-1)    # the tail points at her
    padding (45, 28, 45, 76)

style shop_words is default:
    align (0.5, 0.5)
    textalign 0.5
    font gui.text_font size 40 color "#000000"

## Store screen  ###############################################################
## This screen is for the dept store front

screen dept_store:

    image im.Scale("images/bg dept.webp", 1920, 1080)
    
    imagebutton:
        xpos 1226 ypos 581
        idle im.Scale("images/dept/accessories.webp",394,393)
        hover im.MatrixColor(im.Scale("images/dept/accessories.webp",394,393),im.matrix.brightness(0.2))
        action [Function(mark_explored, "accessories"), Jump("accessories_section")]

    imagebutton:
        xalign 1.0 yalign 1.0
        idle im.Scale("images/dept/dept_clothes.webp",471,569)
        hover im.MatrixColor(im.Scale("images/dept/dept_clothes.webp",471,569),im.matrix.brightness(0.2))
        action [Function(mark_explored, "clothes"), Jump("clothes_section")]

    imagebutton:
        xpos 832 ypos 482
        idle im.Scale("images/dept/exit.webp",254,267)
        hover im.MatrixColor(im.Scale("images/dept/exit.webp",254,267),im.matrix.brightness(0.2))
        action [Function(mark_explored, "dept_exit"), Jump("dept_exit")]

    imagebutton:
        xpos 299 ypos 581
        idle im.Scale("images/dept/stationery.webp",342,399)
        hover im.MatrixColor(im.Scale("images/dept/stationery.webp",342,399),im.matrix.brightness(0.2))
        action None  # Stationery not ready yet. To reopen: action Jump("stationery_section")

    imagebutton:
        xalign 0.0 yalign 1.0
        idle im.Scale("images/dept/cosmetics.webp",470,430)
        hover im.MatrixColor(im.Scale("images/dept/cosmetics.webp",470,430),im.matrix.brightness(0.2))
        action [Function(mark_explored, "cosmetics"), Jump("cosmetics_section")]

    # Name tags. Each one disappears once the player has tapped that thing.
    use name_tag(_("Accessories"), 1370, 700, "accessories")
    use name_tag(_("Clothes"), 1690, 790, "clothes")
    use name_tag(_("Cosmetics"), 220, 850, "cosmetics")
    use name_tag(_("Exit"), 959, 620, "dept_exit", pulse=False)
    # When stationery is ready: use name_tag(_("Stationery"), 470, 700, "stationery")

    use back_button


## Stationery counter

screen stationery_counter(asking=True):
    modal True
    
    # Toggle the day_display off
    on "show" action SetVariable("day_display", False)
    on "hide" action SetVariable("day_display", True)

    image "images/dept/counter_bg.webp"
    image "images/dept/counter_sign.webp" xalign 0.0 yalign 0.0 zoom 0.5
    hbox:
        xalign 0.23 yalign 0.04
        text "Stationery" color '#C2BAA9' size 70
    imagebutton:
        xalign 0.0 yalign 0.0
        idle im.FactorScale("images/back.webp",0.5,0.5)
        hover im.MatrixColor(im.FactorScale("images/back.webp",0.5,0.5),im.matrix.brightness(0.3))
        action [Hide("stationery_counter"),Jump("dept_only")]
    image "images/dept/staff show.webp" xalign 0.75 ypos -0.05 zoom 0.45
    if asking:
        use shop_words(If(len(stationery)==0,"I'm sorry, we are sold out for today.","Which item would you like to know about?"))
    image "images/dept/counter.webp" xalign 0.5 yalign 1.0
    image "images/dept/counter_money.webp" xpos 0.83 yalign 0.0 zoom 0.5 xsize 600
    hbox:
        xalign 0.95 ypos 0.05
        text "¥[money]" color '#404040'
    grid 2 2 xalign 0.5 yalign 0.8:
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.Scale("images/item/pen.jpg",160,160)
            hover im.MatrixColor(im.Scale("images/item/pen.jpg",160,160),im.matrix.brightness(0.5))
            if "pen" not in inventory:
                action Jump("purchase_pen")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.Scale("images/item/notebook.jpg",160,160)
            hover im.MatrixColor(im.Scale("images/item/notebook.jpg",160,160),im.matrix.brightness(0.5))
            if "notebook" not in inventory:
                action Jump("purchase_notebook")

        text "Pen" xalign 0.5 size 40
        text "Notebook" xalign 0.5 size 40

## Accessories counter

screen accessories_counter(asking=True):
    modal True

    # Toggle the day_display off
    on "show" action SetVariable("day_display", False)
    on "hide" action SetVariable("day_display", True)

    image "images/dept/counter_bg.webp"
    image "images/dept/counter_sign.webp" xalign 0.0 yalign 0.0 zoom 0.5
    hbox:
        xalign 0.24 yalign 0.04
        text "Accessories" color '#C2BAA9' size 70
    imagebutton:
        xalign 0.0 yalign 0.0
        idle im.FactorScale("images/back.webp",0.5,0.5)
        hover im.MatrixColor(im.FactorScale("images/back.webp",0.5,0.5),im.matrix.brightness(0.3))
        action [Hide("accessories_counter"),Jump("dept_only")]
    image "images/dept/staff show.webp" xalign 0.65 ypos -0.05 zoom 0.5
    if asking:
        use shop_words(If(len(accessories)==0,"I'm sorry, we are sold out for today.","Which item would you like to know about?"))
    image "images/dept/counter.webp" xalign 0.5 yalign 1.0
    image "images/dept/counter_money.webp" xpos 0.83 yalign 0.0 zoom 0.5 xsize 600
    hbox:
        xalign 0.95 ypos 0.05
        text "¥[money]" color '#404040'

    ## Stand for hair accessories
    image "images/dept/counter_stand.webp" xalign 0.85 yalign 0.25 zoom 0.8
    if "hair_bow" not in wardrobe_hair:
        hbox:
            xalign 0.89 ypos 0.45
            imagebutton xalign 0:
                insensitive im.Scale("images/dept/soldout.webp",160,160)
                idle im.FactorScale("images/item/hair_bow.webp",0.8,0.8)
                hover im.FactorScale(im.MatrixColor("images/item/hair_bow.webp",im.matrix.brightness(0.2)),0.8,0.8)
                action Jump("purchase_hair_bow")
    if "hair_hat" not in wardrobe_hair:
        hbox:
            xalign 0.864 ypos 0.175
            imagebutton xalign 0:
                insensitive im.Scale("images/dept/soldout.webp",160,160)
                idle im.FactorScale("images/item/hair_hat.webp",0.8,0.8)
                hover im.FactorScale(im.MatrixColor("images/item/hair_hat.webp",im.matrix.brightness(0.2)),0.8,0.8)
                action Jump("purchase_hair_hat")
    if "hair_band" not in wardrobe_hair:
        hbox:
            xalign 0.81 ypos 0.25
            imagebutton xalign 0.5:
                insensitive im.Scale("images/dept/soldout.webp",160,160)
                idle im.FactorScale("images/item/hair_band.webp",0.8,0.8)
                hover im.FactorScale(im.MatrixColor("images/item/hair_band.webp",im.matrix.brightness(0.2)),0.8,0.8)
                action Jump("purchase_hair_band")
    if "hair_ribbon" not in wardrobe_hair:
        vbox:
            xalign 0.72 ypos 0.27
            imagebutton xalign 0:
                insensitive im.Scale("images/dept/soldout.webp",160,160)
                idle im.FactorScale("images/item/hair_ribbon.webp",0.8,0.8)
                hover im.FactorScale(im.MatrixColor("images/item/hair_ribbon.webp",im.matrix.brightness(0.2)),0.8,0.8)
                action Jump("purchase_hair_ribbon")
    if "hair_flower" not in wardrobe_hair:
        hbox:
            xalign 0.76 ypos 0.39
            imagebutton xalign 0:
                insensitive im.Scale("images/dept/soldout.webp",160,160)
                idle im.FactorScale("images/item/hair_flower.webp",0.8,0.8)
                hover im.FactorScale(im.MatrixColor("images/item/hair_flower.webp",im.matrix.brightness(0.2)),0.8,0.8)
                action Jump("purchase_hair_flower")

    ## Shelf display for handbags and parasol
    hbox:
        xalign 0.5 ypos 0.57
        imagebutton xalign 1.0:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/hand_round.webp",0.6,0.6)
            hover im.FactorScale(im.MatrixColor("images/item/hand_round.webp",im.matrix.brightness(0.2)),0.6,0.6)
            if "hand_round" not in wardrobe_accessories:
                action Jump("purchase_hand_round")
        imagebutton xalign 1.0:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/hand_evening.webp",0.6,0.6)
            hover im.FactorScale(im.MatrixColor("images/item/hand_evening.webp",im.matrix.brightness(0.2)),0.6,0.6)
            if "hand_evening" not in wardrobe_accessories:
                action Jump("purchase_hand_evening")
        imagebutton xalign 1.0:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/hand_straw.webp",0.6,0.6)
            hover im.FactorScale(im.MatrixColor("images/item/hand_straw.webp",im.matrix.brightness(0.2)),0.6,0.6)
            if "hand_straw" not in wardrobe_accessories:
                action Jump("purchase_hand_straw")
        if "hand_parasol" not in wardrobe_parasol:
            imagebutton ypos -0.18:
                idle im.FactorScale("images/item/hand_parasol.webp",0.5,0.5)
                hover im.FactorScale(im.MatrixColor("images/item/hand_parasol.webp",im.matrix.brightness(0.2)),0.5,0.5)
                action Jump("purchase_hand_parasol")
                at transform:
                    rotate 283
        else:
            image im.FactorScale("images/dept/soldout.webp",0.5,0.5)

    ## Shelf display for shoes
    hbox:
        xalign 0.5 ypos 0.8
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/shoes_koppori.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/shoes_koppori.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "shoes_koppori" not in wardrobe_shoes:
                action Jump("purchase_shoes_koppori")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/shoes_zori.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/shoes_zori.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "shoes_zori" not in wardrobe_shoes:
                action Jump("purchase_shoes_zori")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/shoes_heels.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/shoes_heels.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "shoes_heels" not in wardrobe_shoes:
                action Jump("purchase_shoes_heels")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/shoes_pumps.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/shoes_pumps.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "shoes_pumps" not in wardrobe_shoes:
                action Jump("purchase_shoes_pumps")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/shoes_boots.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/shoes_boots.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "shoes_boots" not in wardrobe_shoes:
                action Jump("purchase_shoes_boots")

screen clothes_counter(asking=True):
    modal True

    # Toggle the day_display off
    on "show" action SetVariable("day_display", False)
    on "hide" action SetVariable("day_display", True)

    image "images/dept/counter_bg.webp"
    image "images/dept/counter_sign.webp" xalign 0.0 yalign 0.0 zoom 0.5
    hbox:
        xalign 0.25 yalign 0.04
        text "Clothing" color '#C2BAA9' size 70
    imagebutton:
        xalign 0.0 yalign 0.0
        idle im.FactorScale("images/back.webp",0.5,0.5)
        hover im.MatrixColor(im.FactorScale("images/back.webp",0.5,0.5),im.matrix.brightness(0.3))
        action [Hide("clothes_counter"),Jump("dept_only")]
    image "images/dept/staff show.webp" xalign 0.75 ypos -0.05 zoom 0.45
    if asking:
        use shop_words(If(len(clothes)==0,"I'm sorry, we are sold out for today.","Which item would you like to know about?"))
    image "images/dept/counter.webp" xalign 0.5 yalign 1.0
    image "images/dept/counter_money.webp" xpos 0.83 yalign 0.0 zoom 0.5 xsize 600
    hbox:
        xalign 0.95 ypos 0.05
        text "¥[money]" color '#404040'
    hbox:
        xalign 0.5 ypos 0.57 spacing 150
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/dress_cute.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/dress_cute.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "dress_cute" not in wardrobe_dress:
                action Jump("purchase_dress_cute")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/dress_hakama.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/dress_hakama.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "dress_hakama" not in wardrobe_dress:
                action Jump("purchase_dress_hakama")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/dress_modern.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/dress_modern.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "dress_modern" not in wardrobe_dress:
                action Jump("purchase_dress_modern")
    hbox:
        xalign 0.5 ypos 0.8 spacing 200
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/dress_flapper.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/dress_flapper.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "dress_flapper" not in wardrobe_dress:
                action Jump("purchase_dress_flapper")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.5,0.5)
            idle im.FactorScale("images/item/dress_prim.webp",0.7,0.7)
            hover im.FactorScale(im.MatrixColor("images/item/dress_prim.webp",im.matrix.brightness(0.2)),0.7,0.7)
            if "dress_prim" not in wardrobe_dress:
                action Jump("purchase_dress_prim")

screen cosmetics_counter(asking=True):
    modal True

    # Toggle the day_display off
    on "show" action SetVariable("day_display", False)
    on "hide" action SetVariable("day_display", True)

    image "images/dept/counter_bg.webp"
    image "images/dept/counter_sign.webp" xalign 0.0 yalign 0.0 zoom 0.5
    hbox:
        xalign 0.25 yalign 0.04
        text "Cosmetics" color '#C2BAA9' size 70
    imagebutton:
        xalign 0.0 yalign 0.0
        idle im.FactorScale("images/back.webp",0.5,0.5)
        hover im.MatrixColor(im.FactorScale("images/back.webp",0.5,0.5),im.matrix.brightness(0.3))
        action [Hide("cosmetics_counter"),Jump("dept_only")]
    image "images/dept/staff show.webp" xalign 0.75 ypos -0.05 zoom 0.45
    if asking:
        use shop_words(If(len(cosmetics)==0,"I'm sorry, we are sold out for today.","Which item would you like to know about?"))
    image "images/dept/counter.webp" xalign 0.5 yalign 1.0
    image "images/dept/counter_money.webp" xpos 0.83 yalign 0.0 zoom 0.5 xsize 600
    hbox:
        xalign 0.95 ypos 0.05
        text "¥[money]" color '#404040'
    hbox:
        xalign 0.5 ypos 0.62 spacing 80
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_eyeshadow_blue.webp",0.6,0.6)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_eyeshadow_blue.webp",im.matrix.brightness(0.2)),0.6,0.6)
            if "shadow_blue" not in wardrobe_eye:
                action Jump("purchase_shadow_blue")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_eyeshadow_brown.webp",0.6,0.6)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_eyeshadow_brown.webp",im.matrix.brightness(0.2)),0.6,0.6)
            if "shadow_brown" not in wardrobe_eye:
                action Jump("purchase_shadow_brown")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_eyeshadow_orange.webp",0.6,0.6)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_eyeshadow_orange.webp",im.matrix.brightness(0.2)),0.6,0.6)
            if "shadow_orange" not in wardrobe_eye:
                action Jump("purchase_shadow_orange")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_eyeshadow_pink.webp",0.6,0.6)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_eyeshadow_pink.webp",im.matrix.brightness(0.2)),0.6,0.6)
            if "shadow_pink" not in wardrobe_eye:
                action Jump("purchase_shadow_pink")
    hbox:
        xalign 0.5 ypos 0.82 spacing 80
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_lipstick_orange.webp",0.3,0.3)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_lipstick_orange.webp",im.matrix.brightness(0.2)),0.3,0.3)
            if "stick_orange" not in wardrobe_lip:
                action Jump("purchase_stick_orange")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_lipstick_peach.webp",0.3,0.3)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_lipstick_peach.webp",im.matrix.brightness(0.2)),0.3,0.3)
            if "stick_peach" not in wardrobe_lip:
                action Jump("purchase_stick_peach")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_lipstick_pink.webp",0.3,0.3)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_lipstick_pink.webp",im.matrix.brightness(0.2)),0.3,0.3)
            if "stick_pink" not in wardrobe_lip:
                action Jump("purchase_stick_pink")
        imagebutton xalign 0.5:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_lipstick_red.webp",0.3,0.3)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_lipstick_red.webp",im.matrix.brightness(0.2)),0.3,0.3)
            if "stick_red" not in wardrobe_lip:
                action Jump("purchase_stick_red")
        imagebutton xalign 0.5 yalign 1.0:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_cheekblush_orange.webp",0.4,0.4)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_cheekblush_orange.webp",im.matrix.brightness(0.2)),0.4,0.4)
            if "blush_orange" not in wardrobe_cheek:
                action Jump("purchase_blush_orange")
        imagebutton xalign 0.5 yalign 1.0:
            insensitive im.FactorScale("images/dept/soldout.webp",0.4,0.4)
            idle im.FactorScale("images/item/makeup_cheekblush_pink.webp",0.4,0.4)
            hover im.FactorScale(im.MatrixColor("images/item/makeup_cheekblush_pink.webp",im.matrix.brightness(0.2)),0.4,0.4)
            if "blush_pink" not in wardrobe_cheek:
                action Jump("purchase_blush_pink")


## Retired script ###

    # if tutorial_mode == True:
    #     # Staff and instructions
    #     image "images/staff show.png" at transform:
    #         xalign 0.5 ypos 0.1 zoom 0.5
    #         easein 0.5 xalign 0.7
    #         pause 1.0
    #         easeout 1.0 xpos 2.0
    #     image "images/speech.webp" xalign 0.45 yalign 0.3 zoom 0.5 at transform:
    #         alpha 0.0
    #         pause 0.5
    #         alpha 1.0
    #         pause 1.0
    #         alpha 0.0
    #     hbox:
    #         xalign 0.45
    #         yalign 0.29
    #         box_wrap True
    #         xmaximum 370
    #         text If("pen" and "notebook" in inventory,"Tap on the doors behind to exit!","Tap on the Stationery display case!") textalign 0.5 yalign 0.5 size 40 at transform:
    #             alpha 0.0
    #             pause 0.5
    #             alpha 1.0
    #             pause 1.0
    #             alpha 0.0
## Shrine screen  ###############################################################
## This screen is for the shrine

screen asakusa_shrine():

    image "images/bg shrine.webp":
        xalign 1.0 yalign 0.5 zoom 0.65

    image "images/shrine/miko happy.webp" at transform:
        xalign 0.63 yalign 0.6 zoom 0.6 
        easein 1.5 xalign 0.9

    image "images/shrine/shrine_counter.webp":
        xalign 1.0 ypos 0.227 zoom 0.8

    image "images/shrine/omikuji_0.webp":
        xalign 0.11 yalign 0.66 zoom 0.8

    # Her words and the button, once she has moved to the side
    fixed:
        at transform:
            alpha 0.0
            pause 1.5
            alpha 1.0
        use shop_words(_("Which charm would you like to know about?"), SHRINE_AREA)
        # Back to her question. It sits where "Buy" and "Don't buy" go once a
        # charm is picked, and the two are never on the screen together.
        hbox:
            style_prefix "kitchen"
            xpos SHRINE_AREA[0] + SHRINE_AREA[2] // 2 xanchor 0.5
            ypos SHRINE_AREA[1] + SHRINE_AREA[3] + 20
            textbutton _("That's all") action Jump("shrine_back")

    imagebutton:
        xpos 0.44 ypos 0.61
        insensitive im.Scale("images/dept/soldout.webp",100,100)
        idle im.FactorScale("images/shrine/omamori_strength.webp",0.18,0.18)
        hover im.MatrixColor(im.FactorScale("images/shrine/omamori_strength.webp",0.18,0.18),im.matrix.brightness(0.2))
        if o_strength > 0:
            action Jump("omamori_strength")

    imagebutton:
        xpos 0.53 ypos 0.61
        insensitive im.Scale("images/dept/soldout.webp",100,100)
        idle im.FactorScale("images/shrine/omamori_money.webp",0.18,0.18)
        hover im.MatrixColor(im.FactorScale("images/shrine/omamori_money.webp",0.18,0.18),im.matrix.brightness(0.2))
        if o_money > 0:
            action Jump("omamori_money")

    imagebutton:
        xpos 0.61 ypos 0.61
        insensitive im.Scale("images/dept/soldout.webp",100,100)
        idle im.FactorScale("images/shrine/omamori_love.webp",0.18,0.18)
        hover im.MatrixColor(im.FactorScale("images/shrine/omamori_love.webp",0.18,0.18),im.matrix.brightness(0.2))
        if o_love > 0:
            action Jump("omamori_love")

    imagebutton:
        xpos 0.7 ypos 0.61
        insensitive im.Scale("images/dept/soldout.webp",100,100)
        idle im.FactorScale("images/shrine/omamori_charisma.webp",0.18,0.18)
        hover im.MatrixColor(im.FactorScale("images/shrine/omamori_charisma.webp",0.18,0.18),im.matrix.brightness(0.2))
        if o_charisma > 0:
            action Jump("omamori_charisma")

    imagebutton:
        xpos 0.78 ypos 0.61
        insensitive im.Scale("images/dept/soldout.webp",100,100)
        idle im.FactorScale("images/shrine/omamori_intelligence.webp",0.18,0.18)
        hover im.MatrixColor(im.FactorScale("images/shrine/omamori_intelligence.webp",0.18,0.18),im.matrix.brightness(0.2))
        if o_intelligence > 0:
            action Jump("omamori_intelligence")

    imagebutton:
        xpos 0.86 ypos 0.61
        insensitive im.Scale("images/dept/soldout.webp",100,100)
        idle im.FactorScale("images/shrine/omamori_job.webp",0.18,0.18)
        hover im.MatrixColor(im.FactorScale("images/shrine/omamori_job.webp",0.18,0.18),im.matrix.brightness(0.2))
        if o_job > 0:
            action Jump("omamori_job")


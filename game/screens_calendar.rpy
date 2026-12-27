## Calendar ####################################################################
## Naomi's month on one page. Every night she crosses off the day.
## The 29th is circled in red: her last day (when totaldays reaches 0).
##
## The page is a picture (gui/calendar_page.png), so it can be redrawn. If the
## squares move, change calendar_spot.
##
## It hangs on the bedroom wall as part of "bg bedroom" (in script.rpy).

# The last day she has crossed off. 0 = none yet
default calendar_crossed = 0

init -1 python:

    # Today's date. The first day (totaldays = 28) is the 1st.
    def calendar_today():
        return 29 - totaldays

    # Days before today are always crossed off, even after a night away
    def calendar_done():
        return max(calendar_crossed, calendar_today() - 1)

    # The top left corner of a day's square on the page
    def calendar_spot(day):
        return (37 + 130 * ((day - 1) % 7), 250 + 140 * ((day - 1) // 7))

    # The page with its crosses
    def calendar_page(st, at):
        parts = [(0, 0), "gui/calendar_page.png"]
        for day in range(1, calendar_done() + 1):
            parts += [calendar_spot(day), "gui/calendar_cross_1.png"]
            parts += [calendar_spot(day), "gui/calendar_cross_2.png"]
        return Composite((1000, 1000), *parts), None

    def calendar_days_left():
        left = 28 - calendar_done()
        if left <= 0:
            return _("Tomorrow is the last day.")
        if left == 1:
            return _("1 day left")
        return _("[left] days left").replace("[left]", str(left))

image calendar_page = DynamicDisplayable(calendar_page)

# The small one on the wall, a little darker to match the room
image calendar_wall = Transform("calendar_page", zoom=0.084, matrixcolor=TintMatrix("#e0c4a0"))

# A stroke of the cross is drawn from left to right
transform calendar_stroke(wait=0.0):
    crop (0, 0, 1, 140)
    pause wait
    linear 0.2 crop (0, 0, 130, 140)

# The page and the words under it, in the middle of the screen
screen calendar_large():
    add Solid("#1a100acc")
    fixed:
        xpos 510 ypos 20
        xysize (1000, 1000)
        at transform:
            zoom 0.9
        add "calendar_page"
        transclude

    text calendar_days_left():
        xalign 0.5 ypos 940
        size 60 font gui.text_font color "#fbf3dc"

# In the bedroom: tap the calendar on the wall to look at it, tap again to close
screen calendar():
    modal True
    zorder 5
    use calendar_large
    button:
        xysize (1920, 1080)
        background None
        action Hide("calendar")

# At night: today is crossed off, then it goes away by itself. Tap to go on.
screen calendar_night():
    modal True
    zorder 5

    default today = calendar_today()
    default marked = False

    on "show" action Play("sound", "calendar_mark.mp3")

    use calendar_large:
        if not marked:
            add "gui/calendar_cross_1.png" pos calendar_spot(today) at calendar_stroke(0.6)
            add "gui/calendar_cross_2.png" pos calendar_spot(today) at calendar_stroke(0.95)

    # Once the cross is drawn, it stays on the page and the count goes down
    if not marked:
        timer 1.25 action [SetVariable("calendar_crossed", today), SetScreenVariable("marked", True)]

    timer 3.2 action Return()

    button:
        xysize (1920, 1080)
        background None
        action [SetVariable("calendar_crossed", today), Return()]

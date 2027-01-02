## Calendar ####################################################################
## Naomi's month on one page. Every night she crosses off the day.
## The 31st is circled in red: her last day, LAST_DAY (when totaldays reaches 0).
##
## The page is two pictures: Jacq's paper (images/bedroom/calendar.webp) with the
## month, squares and dates on top (gui/calendar_grid.png). If the squares move,
## change calendar_grid_spot.
##
## The small one on the bedroom wall is painted into "bg bedroom".
## images/bedroom/bedroom_calendar.webp is the same picture, cut out, so it can
## light up. It doesn't show the crosses.
##
## Events: when Naomi agrees to something, put it on the calendar.
##
##   $ mark_calendar("dance", next_date(6))   -> this Saturday (1 = Mon, 7 = Sun)
##   $ mark_calendar("yujiro_visit", LAST_DAY) -> her last day
##
## New kind of event: add it to calendar_kinds.

# The last day she has crossed off. 0 = none yet
default calendar_crossed = 0

# The events she knows about, and their dates
default calendar_events = {}

# True when there is an event the player hasn't seen on the calendar
default calendar_new = False

# Each kind of event: whose mark it gets, and what it's called under the calendar
define calendar_kinds = {
    "cello_show": ("musician", _("the cello show")),
    "cafe_night": ("musician", _("the cafe night")),
    "hideo_date": ("musician", _("an evening with Hideo")),
    "cafe_concert": ("musician", _("Hideo's night at the cafe")),
    "dance": ("merchant", _("the dance with Yujiro")),
    "yujiro_visit": ("merchant", _("a visit to Yujiro")),
    "movie": ("doctor", _("the movie with Shiro")),
}

# The same marks as in her notebook. Shiro's ticket is a stand-in.
image calendar_mark musician = Transform("musician_note", zoom=0.27)
image calendar_mark merchant = Transform("merchant_seal", zoom=0.27)
image calendar_mark doctor = Transform("gui/calendar_ticket.png", zoom=0.26)

init -1 python:

    # Today's date. The first day (totaldays = 30) is the 1st.
    def calendar_today():
        return LAST_DAY - totaldays

    # Days before today are always crossed off, even after a night away
    def calendar_done():
        return max(calendar_crossed, calendar_today() - 1)

    # Where the grid sits on the paper
    calendar_grid_spot = (31, 115)

    # The top left corner of a day's square on the page
    def calendar_spot(day):
        x, y = calendar_grid_spot
        return (x + 37 + 130 * ((day - 1) % 7), y + 250 + 140 * ((day - 1) // 7))

    # The next Saturday (6), Sunday (7)... Today counts too.
    # first = the earliest date it can be
    def next_date(weekday, first=1):
        day = max(calendar_today(), first)
        while (day - 1) % 7 + 1 != weekday:
            day += 1
        return day

    def mark_calendar(event, day):
        store.calendar_events[event] = day
        if day > calendar_today():
            store.calendar_new = True

    # The events on a day
    def calendar_on(day):
        return [e for e in calendar_events if calendar_events[e] == day]

    # The page with its events and crosses
    def calendar_page(st, at):
        parts = [(0, 0), "images/bedroom/calendar.webp", calendar_grid_spot, "gui/calendar_grid.png"]
        for day in sorted(set(calendar_events.values())):
            x, y = calendar_spot(day)
            parts += [(x + 2, y + 2), Solid("#f0b02038", xysize=(127, 137))]
            # A second event on the same day goes on the left
            for i, event in enumerate(calendar_on(day)[:2]):
                mark = "calendar_mark " + calendar_kinds[event][0]
                parts += [(x + 68 - 64 * i, y + 78), mark]
        for day in range(1, calendar_done() + 1):
            parts += [calendar_spot(day), "gui/calendar_cross_1.png"]
            parts += [calendar_spot(day), "gui/calendar_cross_2.png"]
        return Composite((1040, 1186), *parts), None

    def calendar_days_left():
        left = LAST_DAY - 1 - calendar_done()
        if left <= 0:
            return _("Tomorrow is the last day.")
        if left == 1:
            return _("1 day left")
        return _("[left] days left").replace("[left]", str(left))

    # The next event, counted the same way as the days left
    def calendar_next_event():
        coming = [day for day in calendar_events.values() if day > calendar_today()]
        if not coming:
            return ""
        day = min(coming)
        what = __(" and ").join([__(calendar_kinds[e][1]) for e in calendar_on(day)])
        wait = day - calendar_done() - 1
        if wait <= 0:
            return __("Tomorrow: ") + what
        if wait == 1:
            return __("1 day to ") + what
        return str(wait) + __(" days to ") + what

image calendar_page = DynamicDisplayable(calendar_page)

# The small one on the wall
image calendar_wall = "images/bedroom/bedroom_calendar.webp"

# A stroke of the cross is drawn from left to right
transform calendar_stroke(wait=0.0):
    crop (0, 0, 1, 140)
    pause wait
    linear 0.2 crop (0, 0, 130, 140)

# The page and the words under it, in the middle of the screen
screen calendar_large():
    add Solid("#1a100acc")
    fixed:
        xpos 567 ypos 12
        xysize (1040, 1186)
        at transform:
            zoom 0.755
        add "calendar_page"
        transclude

    text calendar_days_left():
        xalign 0.5 ypos 915
        size 56 font gui.text_font color "#fbf3dc"
    text calendar_next_event():
        xalign 0.5 ypos 985
        size 42 font gui.text_font color "#f0c060"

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

    on "show" action [Play("sound", "calendar_mark.mp3"), SetVariable("calendar_new", False)]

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

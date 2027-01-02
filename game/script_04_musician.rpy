label imperial_theatre:

    $ visit_place("theatre")

    scene bg imperial theatre
    play music "<from 246>cello.mp3" fadein 3 if_changed

    $ location_visits["theatre"] += 1

    $ musician_next = get_musician_action()
    if musician_next:
        call expression musician_next from _call_musician_encounter
    else:
        if flag("musician_show_seen") and not flag("musician_cafe_night_seen"):
            # Between the show and the cafe night
            # No cello: he's in the conductor's office
            stop music fadeout 3.0
            show fans_less with dissolve
            if flag("musician_poster_cellist"):
                if dayofweeknumber == 3:
                    fan "He's playing at the Cafe Diamond tonight!"
                else:
                    fan "He's playing at the Cafe Diamond on Wednesday!"
                naomi happy "(They're all coming!)"
            else:
                if dayofweeknumber == 3:
                    fan "There's music at the Cafe Diamond tonight, isn't there?"
                else:
                    fan "There's music at the Cafe Diamond on Wednesday, isn't there?"
                naomi happy "Yes! Come and listen!"
            fan "I haven't seen Hideo-sama today, though."
            fan "He's been in the conductor's office all morning."
            hide fans_less with dissolve
            if flag("musician_before_night_seen"):
                naomi thinking "(I'd better not disturb him.)"
            else:
                # First visit after the show: he tries to tell her something
                $ set_flag("musician_before_night_seen")
                conductor "I'll need your answer by Thursday."
                show musician shy with dissolve:
                    xalign 0.5
                naomi surprised "Hideo! An answer to what?"
                show musician shy2
                musician "...It's nothing."
                show musician shy
                if dayofweeknumber == 3:
                    $ set_flag("musician_said_tonight")
                    musician "Naomi. About tonight."
                else:
                    musician "Naomi. About Wednesday."
                naomi happy "Everyone's coming! Kirako's polished every spoon in the cafe."
                show musician shy2
                musician "..."
                naomi thinking "Sorry, what were you going to say?"
                show musician happy
                musician "...Nothing. I'll be there."
                show musician shy2
                musician "If it helps."
                hide musician with dissolve
                naomi troubled "(He didn't ask about the pudding.)"
        elif flag("musician_cafe_night_seen") and encounters["musician"] == 9:
            # After the missed cafe night, until he comes back in musician_9
            # No cello: he isn't here
            stop music fadeout 3.0
            show fans_less with dissolve
            if flag("musician_missing_seen"):
                fan "Still no Hideo-sama..."
                hide fans_less with dissolve
                naomi troubled "(Still no song, either.)"
            else:
                $ set_flag("musician_missing_seen")
                fan "Where's Hideo-sama? They've started without him!"
                if flag("musician_poster_cellist"):
                    fan "He never came on Wednesday, either."
                hide fans_less with dissolve
                # Up the stairs, as in musician_5
                show bg imperial theatre:
                    linear 2.0 xalign 0.0 yalign 0.0 zoom 2.0
                pause 2.0
                naomi troubled "(No song today.)"
                show stranger with dissolve:
                    xalign 0.5 ypos 0.05 zoom 1.0
                stranger "Are you lost, miss?"
                naomi surprised "Oh! I'm sorry. I'm a friend of Hideo's."
                stranger "Ah. You must be from the cafe he talks about."
                conductor "I'm the conductor here."
                if flag("musician_before_night_seen"):
                    naomi thinking "(So that's who was waiting for his answer.)"
                naomi relieved "It's nice to meet you, sir."
                naomi troubled "Is he here today?"
                conductor "I was hoping you could tell me."
                conductor "If you see him, tell him I'm still waiting."
                hide stranger with dissolve
                naomi troubled "(So am I.)"
                show bg imperial theatre:
                    linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
                pause 2.0
            naomi thinking "(I should be at the cafe, in case he comes.)"
        else:
            if encounters["musician"] <= 2:
                show fans_less
                naomi thinking "(Hideo's fans are staking out for him again.)"
                fan "I heard the tickets for the next performance are all sold out."
                fan "As expected of Hideo-sama."
                fan "I can't wait to hear his cello solo."
                naomi thinking "(They only ever talk about the cello.)"
                hide fans_less with dissolve
                naomi thinking "(I might have better luck catching him at the cafe.)"
            if 3 < encounters["musician"] <= 4:
                # No cello: he's just left
                stop music fadeout 3.0
                show fans_less
                fan "We just missed Hideo-sama! He's already left."
                naomi thinking "(So did I. He might come by the cafe for pudding.)"
                fan "Do you have any more of that pudding?"
                naomi happy "There's plenty at the cafe, in Asakusa!"
                fan "Maybe Hideo-sama will be there. Let's go!"
                hide fans_less with dissolve
                naomi relieved "(Kirako will be glad.)"
            if 4 < encounters["musician"] <= 10:
                call song_session
            if encounters["musician"] > 10 and not flag("musician_stays_cellist"):
                # He's left the orchestra (musician_9a). The cello is the new cellist
                show fans_less
                if flag("musician_shamisen_told"):
                    # musician_12 looks at this
                    $ set_flag("musician_fan_wrote_down")
                    fan "The shamisen... When was that, again?"
                    $ concert_days = musician_concert_days()
                    if concert_days <= 0:
                        naomi happy "Tonight!"
                    elif concert_days == 1:
                        naomi happy "Tomorrow!"
                    else:
                        naomi happy "In [concert_days] days!"
                    hide fans_less with dissolve
                    naomi relieved "(She wrote it down.)"
                else:
                    $ set_flag("musician_shamisen_told")
                    fan "The new cellist's good."
                    fan "He isn't Hideo-sama, though."
                    naomi troubled "(They miss him.)"
                    fan "...What's he doing now?"
                    if musician_concert_date() == LAST_DAY:
                        # He left on the 30th, so there's no concert to tell them about
                        naomi relieved "He's finishing a song."
                    elif musician_concert_days() == 0:
                        naomi relieved "He's playing at the Cafe Diamond tonight."
                    else:
                        naomi relieved "He's playing at the Cafe Diamond, on the thirtieth."
                    fan "The cello?"
                    naomi happy "The shamisen."
                    fan "...The shamisen?"
                    hide fans_less with dissolve
                    if musician_concert_date() != LAST_DAY:
                        naomi thinking "(Maybe one of them will come.)"
            elif encounters["musician"] > 10 and not flag("musician_stairs_seen"):
                # He stays the cellist: her first visit since he told her
                call musician_stairs
            elif encounters["musician"] > 10:
                # He stays the cellist (musician_9b)
                show fans_less
                fan "Did you hear? Hideo-sama will be playing at the Cafe Diamond."
                fan "Really? When?"
                $ concert_days = musician_concert_days()
                if concert_days <= 0:
                    naomi happy "Tonight!"
                elif concert_days == 1:
                    naomi happy "Tomorrow!"
                else:
                    naomi happy "It'll be in [concert_days] days."
                fan "Let's go and watch him play!"
                fan "I can't wait!"
                hide fans_less with dissolve
                naomi thinking "(We'll need more chairs.)"

    $ timeslot -= 1

    # On weekends, back to the weekend menu that called this
    if dayofweeknumber > 5:
        stop music fadeout 3
        return

    ## Check if morning or afternoon
    if timeslot == 1:
        naomi thinking "(Where should I go next?)"
        stop music fadeout 5
        jump ginza_small
    if timeslot < 1:
        naomi relieved "I'll head home now."
        stop music fadeout 5
        jump evening_time

# He stays the cellist: he waits for her on the stairs where they worked on
# the song. Plays once, before or after the tower. No points
label musician_stairs:
    $ set_flag("musician_stairs_seen")
    stop music fadeout 3.0
    # Up the stairs, as in musician_5
    show bg imperial theatre:
        linear 2.0 xalign 0.0 yalign 0.0 zoom 2.0
    pause 2.0
    naomi thinking "(No song on the stairs today.)"
    show musician shy with dissolve:
        xalign 0.5
    musician "...You came."
    naomi happy "I brought pudding."
    show musician happy
    musician "..."
    show musician shy2
    musician "They've given me my own room now."
    naomi thinking "Then why are you out here?"
    show musician shy
    musician "...You wouldn't have found me in there."
    naomi blush "..."
    conductor "Hideo! They're waiting for you."
    show musician shy2
    musician "I should go."
    hide musician with dissolve
    naomi troubled "(He didn't get to finish his pudding.)"
    show bg imperial theatre:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    pause 2.0
    play music "<from 246>cello.mp3"
    return

# ============================================
# SONG SESSIONS (theatre visits with no story scene)
# ============================================
# next_song_session() in script.rpy picks the first one not seen yet.
# No points, so the route stays level with Yujiro's.

label song_session:
    $ song_session_name = next_song_session()
    show fans_less
    naomi thinking "(His fans are waiting out front again.)"
    stop music fadeout 3.0
    hide fans_less with dissolve
    # Up the stairs, as in musician_5
    show bg imperial theatre:
        linear 2.0 xalign 0.0 yalign 0.0 zoom 2.0
    pause 2.0
    call expression song_session_name
    $ set_flag(song_session_name)
    hide musician with dissolve
    show bg imperial theatre:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    pause 2.0
    play music "<from 246>cello.mp3"
    if encounters["musician"] == 6:
        naomi thinking "(I'll have pudding ready for him at the cafe.)"
    return

label song_session_ways:
    show musician thinking with dissolve:
        xalign 0.5
    musician "Tell me which one's better."
    # play music "shamisen.mp3"
    window hide
    pause
    musician "That's the first."
    window hide
    pause
    show musician shy
    musician "And the second."
    menu:
        naomi thinking "(Which one?)"
        "The first":
            naomi happy "The first!"
        "The second":
            naomi happy "The second!"
    show musician happy
    musician "...I thought so too."
    naomi smirk "You'd have said that either way."
    show musician shy2
    musician "..."
    return

label song_session_spoon:
    show musician thinking with dissolve:
        xalign 0.5
    musician "I keep losing the beat here."
    naomi happy "Hold on."
    naomi thinking "(Tap. Tap, tap. Tap.)"
    show musician shy
    musician "...Is that a pudding spoon?"
    naomi smirk "Do you want the beat or not?"
    # play music "shamisen.mp3"
    window hide
    pause
    show musician happy
    musician "...Again."
    return

label song_session_called:
    # play music "shamisen.mp3"
    naomi relieved "(There's the song.)"
    show musician thinking with dissolve:
        xalign 0.5
    musician "And then it goes..."
    fan "Where's our cellist? They're starting!"
    show musician shy2
    naomi troubled "(He stopped straight away.)"
    musician "I should go."
    naomi troubled "You hadn't finished."
    show musician shy
    musician "...I know."
    return

# Waiting for the show
label song_session_seats:
    show musician thinking with dissolve:
        xalign 0.5
    musician "Do you want to see something?"
    naomi thinking "(He's holding the stage door open.)"
    naomi surprised "(Rows and rows of empty seats.)"
    show musician shy
    musician "It's easier like this."
    naomi thinking "With nobody here?"
    show musician shy2
    musician "Someone used to sit and listen when I practised."
    naomi thinking "Who?"
    musician "...I don't remember."
    naomi relieved "Well, I'll sit. You practise."
    show musician happy
    musician "...Alright."
    window hide
    pause
    return

label song_session_nerves:
    naomi thinking "(No music today.)"
    show musician shy2 with dissolve:
        xalign 0.5
    musician "My hands won't stay still."
    naomi relieved "Then hold this."
    window hide
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    show musician shy
    musician "...It's pudding."
    naomi happy "And now they're busy."
    show musician happy
    musician "..."
    naomi relieved "(We sat on the stairs until it was gone.)"
    hide pudding with dissolve
    return

# Once she's seen the others
label song_session_listen:
    # play music "shamisen.mp3"
    naomi relieved "(I'll just sit here for a while.)"
    window hide
    pause
    show musician happy with dissolve:
        xalign 0.5
    musician "...You're still here."
    naomi happy "I'm still here."
    return

label musician_0:
    show cafetableright zorder 3.0
    show musician shy with dissolve:
        xalign 0.5
    $ musician_name = "???"
    naomi thinking "..."
    musician "..."
    naomi surprised "(Oh! A customer.)"
    naomi happy "Hi! What can I get for you?"
    show musician shy2
    musician "...Pudding, please."
    naomi relieved "One Pudding à la Mode, coming right up!"
    window hide
    show musician shy
    image pudding = "images/cafe/Pudding.webp"
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
        linear 0.1 xzoom 1.0 yzoom 0.9 ypos 0.7
        linear 0.1 xzoom 1.0 yzoom 1.0 ypos 0.7
    pause
    hide pudding
    image pudding_no = "images/cafe/pudding_no.webp"
    image pudding_cherry = "images/cafe/pudding_cherry.webp"
    show pudding_no zorder 3.0:
        xalign 0.5 ypos 0.7 zoom 0.5
    show pudding_cherry zorder 4.0:
        xalign 0.46 ypos 0.75 zoom 0.5
        easeout_circ 0.8 align (0.4, 0.85) knot (0.41, 0.83) zpos 150 zoom 0.6
        ease 0.6 align (0.35, 0.85) knot (0.37, 0.82)
    show musician shy2
    pause
    naomi surprised "..."
    naomi blush "I'm so sorry! The cherry—"
    show musician happy
    musician "...It's fine."
    musician "The pudding's the same either way."
    # musician "Everyone makes mistakes starting out."
    image musician glitched:
        glitch("musician happy")
        pause 0.1
        glitch("musician happy",offset=60,randomkey=None)
        pause 0.1
        glitch("musician happy")
        pause 0.1
        "musician happy"
    show musician glitched
    naomi thinking "(He's... not angry.)"
    naomi relieved "(He's nicer than he looks.)"
    show musician thinking
    musician "You're new here."
    naomi blush "Yes, just started actually."
    naomi thinking "(He knows I'm new.)"
    naomi happy "Have you been coming often?"
    show musician shy
    musician "Just every now and then."
    show musician happy
    musician "When I feel like having pudding."
    naomi happy "(He must like the pudding here.)"
    show musician shy2
    musician "...But it's been quieter lately."
    naomi surprised "Is that so?"
    musician "Yeah, well."
    musician "It's how things are."
    show musician shy
    musician "A new cafe opens, some customers go there."
    naomi thinking "(So there's been competition from other cafes.)"
    naomi happy "You're still here, though."
    show musician happy
    musician "...The pudding's better here."
    naomi relieved "(He really likes the pudding.)"
    naomi relieved "Any ideas how we could get more customers in?"
    show musician thinking
    musician "..."
    musician "More customers.. It's tough."
    naomi troubled "It's fine, you don't have t-"
    show musician shy2
    musician "Well, there's the theatre crowd."
    naomi surprised "Theatre crowd?"
    show musician shy
    musician "After a show, people look for somewhere to go."
    show musician thinking
    musician "...I perform at the Imperial Theatre. In Ginza."
    naomi thinking "(With that shamisen on his back, I suppose.)"
    naomi thinking "(Ginza is a little far. But if he came here just for pudding...)"
    naomi thinking "(If the theatre crowd came too...)"
    naomi angry "(It could save the cafe.)"
    naomi happy "Thank you for the suggestion, I'll talk to the owner."
    naomi thinking "(I should get his name at least.)"
    naomi happy "By the way, I'm Naomi. You are...?"
    show musician shy
    musician "...Hideo."
    naomi relieved "Nice to meet you, Hideo."
    $ musician_name = "Hideo"
    $ write_note("musician", "Met Hideo at the cafe. Dropped the cherry off his pudding. He didn't mind.")
    show musician happy
    musician "Nice meeting you too, Naomi."
    hide musician
    hide pudding_no
    hide pudding_cherry
    with dissolve
    naomi thinking "(The Imperial Theatre.)"
    naomi thinking "(I should go and have a look.)"
    $ story_flags["musician_0_day"] = totaldays
    $ unlock_imp_th = True
    $ open_place("theatre", "Imperial Theatre")
    return

label musician_1:
    show fans_less
    naomi happy "So this is the Imperial Theatre... It's grand!"
    naomi thinking "I hear music from behind the doors."
    naomi pain "Such a lovely music."
    naomi thinking "I wonder what upcoming performances there are."
    show fans_less:
        linear 2.0 xalign 1.0 yalign 0.5 zoom 2.0
    show bg imperial theatre:
        linear 2.0 xalign 1.0 yalign 0.5 zoom 2.0
    pause
    customer "Front row tickets for the next performance."
    ticketer "I only have seats at the back."
    naomi thinking "(This performance seems quite popular.)"
    customer "But I won't be able to see the handsome cellist."
    ticketer "..."
    customer "Better than nothing. I'll take it then."
    naomi thinking "(Handsome cellist? I should check this out.)"
    ticketer "Next please."
    naomi troubled "Uh..."
    ticketer "For the next performance?"
    menu:
        ticketer "There are only a few seats at the last row, one ticket will be 5 yen."
        "I'll take it" if money >= 5:
            $ money -= 5
            naomi happy "I'll take it."
            ticketer "Here you go then."
            window hide
            show ticket_back_new:
                xalign 0.4 yalign 0.6 zpos 0 zoom 0.5
                easein 1.0 xalign 0.5 yalign 0.7 zpos 400 zoom 1.0
            pause
            hide ticket_back_new with moveoutbottom
            $ inventory.update({"ticket_back_new":["Ticket for a seat in the last row."]})
            $ musician_choice += 1
        "I'll pass":
            naomi relieved "I'll pass. Maybe next time."
            ticketer "Alright."
    show fans_less:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    show bg imperial theatre:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    pause
    fan "Did you hear? Hideo-sama was spotted at a cafe in Asakusa."
    naomi surprised "(Hideo?)"
    show fans zorder 2 with dissolve
    play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
    show musician shy zorder 1 with dissolve:
        xalign 1.0 yalign 0.6 zoom 0.4
    fan "There he is! Our cellist!"
    naomi surprised "(He's the handsome cellist?!)"
    naomi troubled "(But that's a shamisen on his back...)"
    show musician surprised zorder 1:
        xalign 1.0 yalign 0.6 zoom 0.4
    naomi thinking "(Did he just see me?)"
    hide musician with dissolve
    fan "Which cafe was it? I'd go just to see him!"
    naomi thinking "(If they knew about Cafe Diamond...)"
    naomi troubled "(It would help Kirako so much.)"
    naomi thinking "(But I should ask him first.)"
    $ write_note("musician", "Hideo's the cellist everyone goes to the Imperial Theatre to see. But that's a shamisen on his back.")
    $ story_flags["musician_1_day"] = totaldays
    $ encounters["musician"] += 1
    return

label musician_2:
    $ encounters["musician"] += 1
    show musician shy with dissolve:
        xalign 0.5
    naomi thinking "..."
    naomi thinking "(How do I ask him about his fans?)"
    musician "..."
    naomi surprised "Oh, sorry!"
    naomi happy "Pudding, yes?"
    window hide
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    show musician thinking
    musician "You're distracted."
    naomi blush "...I was just thinking about how to bring the theatre crowd to the cafe."
    naomi troubled "We might have to close at the end of the month."
    show musician surprised
    musician "...Close?"
    show musician thinking
    musician "Hm."
    musician "How about if you brought the cafe to the theatre?"
    naomi surprised "Cafe to the theatre?"
    show musician shy
    musician "Yeah..."
    show musician thinking
    musician "Some pudding during breaks would be nice."
    naomi smirk "You just want to eat pudding, don't you?"
    show musician happy
    musician "You caught me."
    musician "You can tell them it's my favourite."
    naomi surprised "Is that alright?"
    show musician shy2
    musician "...If it helps."
    hide musician
    hide pudding
    with dissolve
    $ write_note("musician", "Hideo says to bring some pudding to the theatre. I think he just wants the pudding.")
    naomi thinking "(But still, it's an idea.)"
    naomi thinking "(I'll bring some pudding when I visit the theatre.)"
    return

label musician_3:
    show fans_less
    $ encounters["musician"] += 1
    naomi thinking "(Hideo's fans are here as usual.)"
    naomi thinking "(I've brought the puddings from the cafe.)"
    naomi happy "Pudding from the Cafe Diamond! Would you like to try some?"
    fan "Cafe Diamond? Isn't that in Asakusa?"
    fan "Hideo-sama was spotted in Asakusa!"
    naomi thinking "(He did say I could tell them.)"
    naomi relieved "This pudding's his favourite."
    fan "The same pudding as Hideo-sama? Give me one!"
    fan "I'll have a pudding too, please!"
    naomi troubled "I'm sorry, we are out of pudding."
    naomi happy "But there's more at the cafe!"
    fan "Will Hideo-sama be there?"
    naomi troubled "I can't promise that."
    naomi happy "Only the pudding."
    fan "I'll take my chances. How do we get there?"
    naomi surprised "(That cello... Is that him?)"
    menu:
        naomi thinking "(I should show them the way. But this music...)"
        "Guide the customers":
            naomi happy "Please follow me, I will bring you to the cafe."
            $ write_note("musician", "Brought Hideo's fans to the cafe for pudding. They loved it.")
            fan "Lead the way!"
            naomi thinking "(I'll listen properly next time.)"
            scene bg caferight
            show fans_less
            show cafetableright zorder 3.0
            with dissolve
            fan "Pudding, please!"
            naomi happy "Coming right up!"
            show pudding zorder 3.0:
                xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
                easein 1.0 ypos 0.7 zpos 0
            fan "The food is delicious!"
            fan "I'll come again to see if I can catch Hideo."
            naomi relieved "(He was right about the theatre crowd.)"
            naomi happy "(Kirako will be so happy.)"
            show kirako pout with dissolve
            kirako "Naomi dear, have you seen the spoons?"
            naomi happy "They're all out on the tables."
            show kirako happy
            kirako "...So they are."
            hide kirako with dissolve
            naomi happy "Thank you for your patronage!"
            hide fans_less
            hide pudding
            with dissolve
            # Sets kirako_theatre_seen, so it won't play again after a shift
            call kirako_theatre_talk
            $ tips = renpy.random.randint(12, 15)
            $ money += tips
            kirako "Here you go, [tips] yen in tips today."
            naomi surprised "(That's more than I usually get!)"

            # Not returning to imperial_theatre, so drop its return address
            $ renpy.pop_call()
            # Deduct timeslot and check if morning or afternoon
            $ timeslot -= 1
            # On weekends, back to the weekend menu
            if dayofweeknumber > 5:
                return
            if timeslot >= 1:
                jump cafe_afternoon
            jump cafe_evening
        "Listen to music":    
            naomi troubled "It's near the tram stop in Asakusa. You can't miss it!"
            fan "Oh... Maybe another day, then."
            fan "I'll go! I want that pudding."
            hide fans_less with dissolve
            naomi sleepy "(I'll just listen for a while.)"
            stop music fadeout 3
            window hide
            show musician thinking:
                xalign 0.5
            with dissolve
            pause
            musician "...Naomi?"
            naomi surprised "Hideo?"
            musician "What are you doing here?"
            naomi blush "Listening."
            show musician shy
            musician "...It's only rehearsal."
            naomi happy "I liked it."
            show musician shy2
            show screen musician_sign
            musician "..."
            show musician shy
            musician "How did the pudding go?"
            naomi happy "It sold out within minutes!"
            show musician happy
            musician "I'm glad."
            musician "I've got to get back to practice now."
            hide musician with dissolve
            play music "<from 246>cello.mp3"
            naomi troubled "(I hope the others found their way to the cafe.)"
            naomi relieved "(But I'm glad I stayed.)"
            $ add_point("musician")
            $ write_note("musician", "Stayed at the theatre to hear Hideo rehearse. He said it was only rehearsal.", True)
            return


label musician_4:
    show cafetableright zorder 3.0
    show fans_less with dissolve
    naomi happy "(The theatre crowd's back for more pudding!)"
    show musician shy with dissolve:
        xalign 0.5
    naomi happy "Hi! The usual?"
    musician "Yes, please."
    window hide
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    hide fans_less with dissolve
    naomi happy "I've been meaning to ask. You're the cellist, right?"
    show musician shy
    musician "Yeah."
    naomi thinking "But that's a shamisen."
    show musician shy2
    musician "...Yes."
    show musician shy
    musician "It doesn't fit in an orchestra."
    musician "I play the cello now."
    naomi thinking "Why the change?"
    show musician shy2
    musician "...Nobody came to hear the shamisen."
    naomi troubled "(He says it like it doesn't matter.)"
    menu:
        naomi thinking "(What should I say?)"
        "They come for you now":
            $ write_note("musician", "Told Hideo how much his fans love the cello. He said they do.")
            naomi happy "Well, they come for you now! Your fans love the cello."
            show musician happy
            musician "...Yeah. They do."
            naomi thinking "How long have you been playing it?"
            musician "About half a year."
            naomi surprised "Only half a year?!"
            show musician shy
            musician "I practised a lot."
            naomi troubled "(He's stopped smiling.)"
        "But you still carry it":
            $ add_point("musician")
            $ write_note("musician", "Hideo still carries his shamisen everywhere. Told him I'd love to hear it someday.", True)
            naomi thinking "But you still carry it with you."
            show musician surprised
            musician "..."
            show musician shy2
            show screen musician_sign
            musician "...I'm just used to having it with me."
            naomi relieved "I'd love to hear it someday."
            show musician shy
            musician "...Maybe someday."
    naomi relieved "I'll get you another pudding."
    show musician surprised
    musician "I haven't finished this one."
    naomi smirk "Then you'll have to stay a little longer."
    naomi blush "(Why did I say that?)"
    show musician happy
    musician "...Alright."
    hide musician
    hide pudding
    with dissolve
    return

label musician_5:
    stop music fadeout 3.0
    show fans_less
    $ encounters["musician"] += 1
    naomi happy "Pudding from the Cafe Diamond! It's Hideo's favorite pudding."
    fan "The pudding! I want one."
    naomi happy "Here you go! Come visit our cafe in Asakusa!"
    fan "I visited, but Hideo wasn't there."
    naomi troubled "(They only come if they think he'll be there.)"
    play music "<from 135 to 155>cello.mp3"
    fan "Hush! Hideo is playing."
    naomi surprised "(Everyone stopped to listen.)"
    naomi happy "(If he played at the cafe like this...)"
    stop music fadeout 3.0
    hide fans_less with dissolve
    naomi thinking "(He should be on his break now.)"

    # Up the stairs, away from the crowd
    show bg imperial theatre:
        linear 2.0 xalign 0.0 yalign 0.0 zoom 2.0
    pause 2.0
    # play music "shamisen.mp3" fadein 1.0
    naomi surprised "(That's not the cello.)"
    naomi thinking "(Such a lonesome tune...)"
    naomi troubled "(It keeps stopping at the same part.)"
    window hide
    pause
    naomi sleepy "Hm, hm-hm..."
    # if persistent.haptics_enabled:
    #     $ renpy.vibrate(0.5)
    # naomi pain "(Ah!)" with vpunch
    stop music fadeout 1.0
    show musician surprised with dissolve:
        xalign 0.5
    musician "...Naomi?"
    naomi surprised "Sorry! I didn't mean to listen in."
    musician "What you hummed."
    show musician thinking
    musician "That's the part I can't finish."
    naomi surprised "It is?"
    show musician troubled
    musician "How did you know it?"
    naomi troubled "I don't know. It was just... there."
    $ write_clue("musician", 1)
    show musician shy
    musician "..."
    menu:
        naomi thinking "(What should I say?)"
        "Your fans would love this":
            $ set_flag("musician_visits_more")
            $ write_note("musician", "Told Hideo his fans would love the song. He's going to come by the cafe more often.")
            naomi happy "Your fans would love this!"
            show musician thinking
            musician "...This?"
            show musician shy
            musician "They come for the cello."
            naomi troubled "(He's putting it away...)"
            naomi thinking "One of them went to the cafe looking for you."
            show musician shy2
            musician "...I could come by more often. If it helps."
            naomi happy "It would!"
            naomi relieved "(That should fill the tables.)"
        "Could you play it again?":
            $ add_point("musician")
            $ write_note("musician", "Asked Hideo to play his song again, and hummed along. He said it fits.", True)
            naomi relieved "Could you play it again?"
            show musician surprised
            musician "...Now?"
            naomi happy "Before I forget how it goes."
            show musician shy
            # play music "shamisen.mp3"
            window hide
            pause
            naomi sleepy "Hm, hm-hm..."
            show musician thinking
            musician "..."
            show musician happy
            show screen musician_sign
            musician "It fits."
            naomi relieved "(I've never seen him smile like that.)"
            stop music fadeout 1.0
    naomi happy "Oh! I hid a pudding for you."
    show musician happy
    musician "...You hid one?"
    naomi smirk "From your fans."
    show musician shy
    musician "I should head back."
    show musician shy2
    musician "That part you hummed."
    naomi thinking "Yes?"
    musician "...Don't forget it."
    naomi blush "(As if I could.)"
    hide musician with dissolve
    show bg imperial theatre:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    pause 2.0
    play music "<from 246>cello.mp3"
    naomi troubled "(How did I know that song?)"
    return

# label musician_5:
#     stop music fadeout 3.0
#     show fans_less
#     $ encounters["musician"] += 1
#     naomi happy "Pudding from the Cafe Diamond! It's Hideo's favorite pudding."
#     fan "The pudding! I want one."
#     naomi happy "Here you go! Come visit our cafe in Asakusa!"
#     fan "I visited, but Hideo wasn't there."
#     fan "Is this really Hideo's favorite pudding?"
#     naomi troubled "(People are doubting.)"
#     naomi thinking "(I need to create an opportunity for them to see Hideo at the cafe...)"
#     play music "<from 135 to 155>cello.mp3"
#     fan "Hush! Hideo is playing."
#     naomi thinking "..."
#     naomi surprised "(This music!)"
#     show bg imperial theatre as theatre_copy at atl_dizzy
#     if persistent.haptics_enabled:
#         $ renpy.vibrate(0.5)
#     naomi pain "(It makes me feel...)" with vpunch
#     naomi troubled "(What was that?)"
#     naomi troubled "..."
#     naomi surprised "(Around me, people are stopping to listen.)"
#     naomi happy "That's it!"
#     naomi happy "If I can get Hideo to play at the cafe, people will come."
#     naomi thinking "Now I need to convince Hideo to help."
#     return


label musician_6:
    show cafetableright zorder 3.0
    show musician shy zorder 2.0 with dissolve:
        xalign 0.5
    naomi happy "Welcome back! The usual?"
    musician "Yes, please."
    window hide
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    naomi thinking "(He's writing something on a napkin.)"
    show fans_less zorder 1.0 with dissolve
    if flag("musician_visits_more"):
        fan "Hideo-sama! I loved your cello solo!"
        show musician shy2
        musician "...Thank you."
        naomi happy "(Every table's taken!)"
        naomi troubled "(But he's hidden the napkin.)"
    else:
        naomi relieved "(His fans haven't spotted him in the corner yet.)"
    hide fans_less with dissolve

    # The song
    show musician shy
    musician "I wrote it down. The part you hummed."
    naomi happy "Let me see!"
    show musician thinking
    musician "It fits. But I don't know where it goes next."
    naomi happy "Show me."
    naomi thinking "(He taps it out on the table.)"
    naomi blush "(Such slender fingers...)"
    naomi surprised "(The song, Naomi. Listen to the song.)"
    naomi thinking "(It climbs, and climbs... then it just stops.)"
    menu:
        naomi thinking "(What should come next?)"
        "It should rise":
            $ story_flags["song_next"] = "rise"
            naomi happy "Up! Like someone's answering."
            naomi sleepy "Hm, hm-HM..."
        "It should rest":
            $ story_flags["song_next"] = "rest"
            naomi relieved "Let it rest. Like it's catching its breath."
            naomi sleepy "Hm... hm..."
    show musician surprised
    musician "..."
    naomi thinking "(He's writing so fast.)"
    show musician happy
    musician "This is good."

    # The cafe night
    naomi relieved "(It's too good to stay on a napkin.)"
    naomi troubled "(And Kirako needs a full house...)"
    naomi troubled "Hideo, can I ask you something? You can say no."
    show musician shy
    musician "Hm?"
    naomi thinking "Would you play here? Just for one night."
    naomi troubled "One full night could cover the month."
    show musician shy2
    musician "...If it helps."
    show musician thinking
    musician "Could I play this?"
    naomi surprised "Our song?"
    show musician happy
    musician "...Our song."
    show musician shy
    musician "It's not finished."
    naomi happy "Then we'll finish it!"
    show musician happy
    if musician_8_condition():
        musician "After the next show, then."
    else:
        # His last show was on the 20th
        musician "When they give me a free night, then."
    hide musician
    hide pudding
    with dissolve
    naomi blush "(Did I just say 'our song'?)"

    # The poster
    show kirako happy with dissolve
    kirako "A concert, in my cafe?"
    naomi happy "For one night!"
    show kirako wink
    kirako "Then we need a poster, darling."
    show kirako happy
    menu:
        kirako "What should it say?"
        "The cellist, Hideo":
            $ set_flag("musician_poster_cellist")
            $ write_note("musician", "Put 'The cellist, Hideo' on the poster. The seats are going fast.")
            naomi thinking "(They'll come for the cellist. Then they'll hear the song.)"
            naomi happy "The cellist of the Imperial Theatre!"
            kirako "Nice and big, so they can read it from the tram."
            show fans_less behind kirako with dissolve
            fan "Hideo-sama, here? Save me a seat!"
            fan "Me too! Two seats!"
            naomi happy "(It's filling up already!)"
            hide fans_less with dissolve
        "A night of music":
            $ add_point("musician")
            $ write_note("musician", "Put 'A night of music' on the poster, the way Hideo wants it. One seat taken so far.", True)
            naomi thinking "Just... a night of music."
            show kirako pout
            kirako "Not his name? That's what sells, dear."
            naomi thinking "It's what he wants to play."
            show kirako happy
            show screen musician_sign
            kirako "...Then that's what it should say."
            customer "Music? That sounds nice. One seat, please."
            naomi troubled "(One seat. It's a start.)"
    hide kirako with dissolve
    return

label musician_7:
    show fans_less
    $ encounters["musician"] += 1
    if flag("musician_poster_cellist"):
        fan "Did you see the poster? Hideo-sama's playing at the Cafe Diamond!"
        fan "I've already got my seat!"
        naomi happy "(Word's getting around!)"
    else:
        fan "Did you see that poster? A night of music, at the Cafe Diamond."
        fan "Who's playing?"
        fan "It doesn't say."
        naomi relieved "(At least they're curious.)"
    stop music fadeout 3.0
    hide fans_less with dissolve

    # Up the stairs, as in musician_5
    show bg imperial theatre:
        linear 2.0 xalign 0.0 yalign 0.0 zoom 2.0
    pause 2.0
    # play music "shamisen.mp3" fadein 1.0
    naomi relieved "(There's our song.)"
    stop music fadeout 1.0
    show musician thinking with dissolve:
        xalign 0.5
    musician "...No. Not that."
    naomi thinking "Stuck?"
    show musician shy
    if story_flags.get("song_next") == "rise":
        musician "The part where it rises is good."
    else:
        musician "The part where it rests is good."
    show musician thinking
    musician "But every ending sounds wrong."
    naomi happy "Play me the last one."
    naomi blush "(It's just the two of us up here.)"
    window hide
    pause
    naomi thinking "(It just fades away.)"
    menu:
        naomi thinking "(How can I help?)"
        "End it on a high note":
            $ set_flag("musician_high_note")
            $ write_note("musician", "Gave Hideo's song a high note to end on. He says they'll love it.")
            naomi thinking "What if it ended on a high note?"
            naomi happy "Then everyone would leave smiling."
            naomi sleepy "Hm-hm, hm-HM!"
            show musician shy
            musician "Like this?"
            naomi happy "That's it! They'll love it."
            show musician happy
            musician "...Yeah. They will."
            naomi relieved "(We have an ending!)"
            naomi thinking "(It just doesn't sound like the rest of the song.)"
        "End it your way":
            $ add_point("musician")
            $ write_note("musician", "Told Hideo to end the song his way. He doesn't know what that is yet.", True)
            naomi relieved "It's your song. End it your way."
            show musician surprised
            musician "...My way?"
            show musician thinking
            musician "..."
            show musician shy
            show screen musician_sign
            musician "I don't know what that is yet."
            naomi happy "Then take your time. It'll come."
            show musician happy
            musician "...Alright."
            naomi troubled "(I hope we find it before the cafe night.)"
    fan "Hideo-sama! They're calling for you!"
    show musician shy
    naomi thinking "(He's putting the shamisen away already.)"
    show musician shy2
    musician "I should go."
    hide musician with dissolve
    show bg imperial theatre:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    pause 2.0
    play music "<from 246>cello.mp3"
    naomi troubled "(And there's the cello.)"
    return

label musician_8:
    show fans_less
    fan "Only a few days until the show!"
    if flag("musician_poster_cellist"):
        fan "And then the cafe night. Twice in one month!"
    else:
        fan "I got the best seat. I can't wait!"
    stop music fadeout 3.0
    hide fans_less with dissolve

    # Up the stairs, as in musician_5
    show bg imperial theatre:
        linear 2.0 xalign 0.0 yalign 0.0 zoom 2.0
    pause 2.0
    naomi troubled "(It's quiet up here today.)"
    show musician shy with dissolve:
        xalign 0.5
    naomi happy "There you are! I hid a pudding for you."
    musician "...I'm not hungry right now."
    naomi surprised "(He doesn't want pudding?)"
    naomi troubled "Is something wrong?"
    show musician shy2
    musician "No, I'm just."
    show musician shy
    musician "..."
    musician "I hope I won't mess up."
    naomi thinking "The show, or the cafe night?"
    musician "...Both."
    show musician thinking
    musician "With the cello, I know what they want to hear."
    naomi troubled "(And with the shamisen, he doesn't.)"
    if flag("musician_high_note"):
        musician "At least the song's finished."
    else:
        musician "And the song still isn't finished."
    menu:
        naomi troubled "(How should I encourage him?)"
        "Everyone's cheering you":
            $ write_note("musician", "Told Hideo that nobody's waiting for him to mess up. He's playing this Saturday.")
            naomi happy "Everyone's cheering for you, you know."
            naomi relieved "Nobody's waiting for you to mess up."
            show musician happy
            musician "...Yeah. They're not."
            naomi relieved "(That seemed to help.)"
        "Play for one person":
            $ add_point("musician")
            $ write_note("musician", "Told Hideo to play for just one person. He said that could work.", True)
            naomi thinking "What if you don't play for everyone?"
            show musician surprised
            naomi relieved "Just one person."
            show musician thinking
            musician "One person..."
            show musician shy
            show screen musician_sign
            musician "That could work."

    # The invitation: this is what starts the show
    show musician shy2
    musician "Umm..."
    show musician shy
    musician "Will you come this Saturday?"
    naomi blush "(He's asking me himself.)"
    if "ticket_back_new" in inventory:
        naomi happy "Of course! I've already got a seat in the back."
        show musician surprised
        musician "...You do?"
    else:
        naomi troubled "I'd love to, but it must be sold out by now."
        show musician shy2
        musician "..."
        musician "I have one."
        window hide
        show ticket_back_new:
            xalign 0.4 yalign 0.6 zpos 0 zoom 0.5
            easein 1.0 xalign 0.5 yalign 0.7 zpos 400 zoom 1.0
        pause
        show musician shy
        musician "It's only the last row."
        naomi surprised "You kept one for me?"
        musician "...In case."
        naomi happy "Thank you."
        hide ticket_back_new with moveoutbottom
        $ inventory.update({"ticket_back_new":["Ticket for a seat in the last row."]})
        # musician_show needs this ticket in the inventory
    naomi happy "I'll be cheering you on from behind!"
    naomi happy "And then Wednesday's our turn."
    $ musician_event = 1
    # The show is on the 13th at the earliest, and the cafe night comes after it
    $ mark_calendar("cello_show", next_date(6, 13))
    $ mark_calendar("cafe_night", next_date(3, calendar_events["cello_show"]))
    show musician happy
    musician "Thanks. I'll do my best."
    naomi smirk "Take the pudding. You'll want it later."
    musician "...Alright."
    hide musician with dissolve
    show bg imperial theatre:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    pause 2.0
    play music "<from 246>cello.mp3"
    naomi relieved "(He took the pudding.)"
    $ encounters["musician"] += 1
    return

# She reaches this point after Friday the 19th: his show at the theatre was on the
# 20th, without her. With no one to ask him what he wants, he has said yes to the
# orchestra, so the route goes on as the cellist path (musician_9b): the evening
# out, his concert on the 30th, and an ordinary ending (she has 5 points at most).
label musician_8_late:
    $ set_flag("musician_show_missed")
    show fans_less
    fan "Were you there on the twentieth? His solo!"
    fan "I cried. Twice."
    naomi troubled "(His show. I missed it.)"
    stop music fadeout 3.0
    hide fans_less with dissolve

    # Up the stairs, as in musician_5
    show bg imperial theatre:
        linear 2.0 xalign 0.0 yalign 0.0 zoom 2.0
    pause 2.0
    naomi troubled "(It's quiet up here today.)"
    show musician shy2 with dissolve:
        xalign 0.5
    musician "...Naomi."
    naomi troubled "I missed your show. I'm sorry."
    show musician shy
    musician "It's alright. You've been busy."
    if "ticket_back_new" in inventory:
        naomi troubled "I even had a ticket. The last row."
        show musician shy2
        musician "...I looked. All the way to the back."
    naomi thinking "How did it go?"
    show musician happy
    musician "They stood up. All of them."
    naomi relieved "Of course they did."
    naomi happy "And our song? Can I hear it?"
    show musician shy2
    musician "..."
    show musician shy
    musician "The orchestra's offered me a permanent place."
    naomi surprised "They have?"
    # He said yes: the flag, the concert date, and "I owe you a night"
    call musician_9b_talk
    # Skips the show, the cafe night and his answer: on to musician_11
    $ encounters["musician"] = 11
    show bg imperial theatre:
        linear 2.0 xalign 0.5 yalign 0.5 zoom 1.0
    pause 2.0
    play music "<from 246>cello.mp3"
    naomi troubled "(I asked about our song. He never answered.)"
    return

label musician_show:
    $ set_flag("musician_show_seen")
    $ story_flags["musician_show_day"] = totaldays
    # Front seat: she's listened to him most of the time (4 of 6 points)
    if relationship_points["musician"] >= 4:
        $ set_flag("pre_musician_event_1")
    scene bg cafeleft with dissolve
    naomi thinking "I'll head to the theatre now for the performance."
    # At theatre
    hide cafetableright
    hide bg caferight
    show bg imperial theatre
    show fans zorder 2
    with fade
    stop music fadeout 3.0
    naomi thinking "It's still early but there are so many people..."
    if flag("pre_musician_event_1"):
        play sound "<from 1 to 6>fangirl.mp3"
        show musician troubled zorder 1 with dissolve:
            xalign 1.0 yalign 0.6 zoom 0.4
        fan "He's here!"
        naomi thinking "What's happening?"
        play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
        show musician surprised zorder 3 with dissolve:
            xalign 0.8 yalign 1.0 zoom 0.9
        fan "Hideo, we love you!!"
        show musician surprised zorder 3 with dissolve:
            xalign 0.5 yalign 0.5 zoom 1.5
        musician "Naomi!"
        naomi surprised "Hideo?"
        show musician shy2:
            zoom 1.2
        musician "..."
        naomi blush "Wha- Shouldn't you be-"
        show musician shy:
            zoom 1.2
        musician "I, uh... I saved this seat for you."
        window hide
        show ticket_front_new zorder 4:
            xalign 0.6 yalign 0.6 zpos 0 zoom 0.5
            easein 1.0 xalign 0.5 yalign 0.7 zpos 400 zoom 1.0
        pause
        naomi troubled "I already have a-"
        show musician troubled:
            zoom 1.2
        musician "...This one's closer."
        naomi blush "Um, sure! I- I can sit here instead."
        naomi surprised "(This seat is right in the centre!)"
        hide ticket_front_new with moveoutbottom
        $ inventory.update({"ticket_front_new":["Ticket for a seat in the front."]})
        show musician shy2:
            zoom 1.2
        play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
        fan "Hideo!!!"
        fan "Who's that girl?"
        show musician troubled:
            zoom 1.2
        musician "I've got to be backstage now."
        naomi blush "I'll be cheering you on!"
        show musician happy:
            zoom 1.2
        musician "Thanks."
        play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
        show musician shy zorder 1 with dissolve:
            xalign 1.0 yalign 0.6 zoom 0.4
        fan "Hideo! We love you!"
        hide musician with dissolve
        naomi blush "(Did he come out just to pass me this?)"
        fan "Hideo? Where did he go??"
        fan "Who's that girl he was talking to?"
        naomi thinking "(Uh oh, I'd better go look for my seat.)"
    # Cutscene
    $ day_display = False
    hide fans
    if flag("pre_musician_event_1"):
        $ inventory.update({"ticket_front_used":["A used ticket for a seat in the front row."]})
        $ del inventory["ticket_front_new"]
        # She doesn't need the back-row ticket any more
        $ inventory.pop("ticket_back_new", None)
        show musician_cutscene_11 with Fade(2.0,0.5,0.5)
        $ persistent.musician_cutscene_1_unlocked = True
    else:
        $ inventory.update({"ticket_back_used":["A used ticket for a seat in the back row."]})
        $ del inventory["ticket_back_new"]
        show black1:
            xalign 0.5 yalign 1.0 #full close
        show black2:
            xalign 0.5 yalign 0.0 #full close
        show musician_cutscene_11:
            zoom 0.4 xalign 0.6 yalign 0.7 matrixcolor BrightnessMatrix(-0.2)
        with Fade(2.0,0.5,0.5)
    play music "<from 0 to 43.5>cello.mp3"
    pause
    naomi surprised "(Hideo?)"
    naomi surprised "(He's different up there.)"
    naomi thinking "(Every note's perfect.)"
    if flag("pre_musician_event_1"):
        show musician_cutscene_12
        window hide
        pause
        naomi blush "(Is he looking at me?)"
        show musician_cutscene_12 as cutscene_copy at atl_dizzy
        naomi pain "(Ah!)"
        window hide
        stop music fadeout 2.0

        # Dream: the music room at school
        scene black with Pixellate(2.0, 5)
        show text "{color=#ffffff}Late sun on the floor. Rows of empty chairs.{/color}":
            xalign 0.5 yalign 0.5
        with dissolve
        pause
        show text "{color=#ffffff}The same few notes, over and over.{/color}":
            xalign 0.5 yalign 0.5
        with dissolve
        pause
        show text "{color=#ffffff}'Sorry. It's not finished.'{/color}":
            xalign 0.7 yalign 0.4
        with dissolve
        pause
        show text "{color=#ffffff}Don't stop... I want to hear the rest.{/color}":
            xalign 0.5 yalign 0.8
        with dissolve
        pause
        show text "{color=#ffffff}And the notes begin again.{/color}":
            xalign 0.5 yalign 0.5
        with dissolve
        pause
        hide text with dissolve
    else:
        naomi troubled "(From back here, he looks like everyone else's Hideo.)"
        naomi blush "(...I don't like that.)"
        hide black1
        hide black2
    show bg imperial theatre
    show fans zorder 2
    hide musician_cutscene_11
    with Fade(2.0,0.5,2.0)
    stop music fadeout 5.0
    $ day_display = True
    if flag("pre_musician_event_1"):
        play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
        naomi pain "(An empty room...?)"
        naomi troubled "(Was it just my imagination?)"
    naomi relieved "That was intense."
    naomi happy "I think I can understand now why he has so many fans."
    naomi thinking "(But it's nothing like when he plays our song.)"
    if flag("pre_musician_event_1"):
        play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
        show musician shy zorder 1 with dissolve:
            xalign 1.0 yalign 0.6 zoom 0.4
        fan "He's here!!"
        show musician shy2 zorder 3 with dissolve:
            xalign 0.8 yalign 1.0 zoom 0.9
        play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
        fan "Hideo, we love you!!"
        show musician happy with dissolve:
            yalign 0.5 xalign 0.5 zoom 1.2
        musician "Thanks for coming."
        naomi blush "Hideo! That was..."
        naomi blush "(I can't find the word.)"
        show musician thinking:
            zoom 1.2
        musician "I was less nervous than I thought."
        show musician shy2:
            zoom 1.2
        musician "I just..."
        show musician shy:
            zoom 1.2
        musician "...Played for one person."
        naomi surprised "One person?"
        show musician shy2:
            zoom 1.2
        musician "..."
        naomi blush "(He's looking away.)"
        play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
        fan "Hideo!! We love you!"
        fan "The conductor's looking for him!"
        musician "...Are you heading back to the cafe?"
        naomi thinking "Yes, why?"
        show musician shy:
            zoom 1.2
        musician "I could walk with you. If that's alright."
        naomi blush "Sure!"
        show musician happy zorder 3 with dissolve:
            xalign 0.8 yalign 1.0 zoom 0.9
        musician "The back door, then."
        show musician shy zorder 1 with dissolve:
            xalign 1.0 yalign 0.6 zoom 0.4
        play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
        fan "Hideo!!"
        stop sound fadeout 1.0
        hide musician
    else:
        naomi troubled "His fans are all waiting for him to come out."
        play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
        show musician shy zorder 1 with dissolve:
            xalign 1.0 yalign 0.6 zoom 0.4
        fan "Look, the conductor's shaking his hand!"
        naomi thinking "(He isn't smiling.)"
        hide musician with dissolve
        naomi troubled "I should head off quickly."
    #### Back home
    hide fans
    hide bg dancehall
    show bg cafeleft
    with fade
    if flag("pre_musician_event_1"):
        show musician shy2:
            xalign 0.5
        show table_left:
            xalign 1.0 yalign 1.0 zoom 0.5
        naomi troubled "(He's been quiet the whole way back.)"
        show musician shy
        musician "...It's quiet here."
        menu:
            naomi thinking "(What should I say?)"
            "See? You didn't mess up":
                $ write_note("musician", "Told Hideo he didn't mess up, and that everyone was cheering. He didn't say much.")
                naomi smirk "See? You didn't mess up."
                naomi happy "And everyone was cheering for you."
                show musician happy
                musician "...Yeah. They were."
                naomi happy "Wait till they hear you here!"
                show musician shy2
                musician "..."
                naomi relieved "(He must be worn out.)"
            "You look tired":
                $ add_point("musician")
                $ write_note("musician", "Hideo looked tired after the show. Got him a pudding and let him stay.", True)
                naomi relieved "You look tired. Sit, I'll get your pudding."
                show musician surprised
                musician "..."
                show musician shy
                show screen musician_sign
                musician "Could I stay a while?"
                naomi happy "As long as you like."
                show musician shy2
                musician "The conductor wants to see me on Monday."
                naomi thinking "What about?"
                musician "...He didn't say."
        show musician shy
        musician "The cafe night. It'll help, won't it?"
        naomi happy "It really will."
        show musician happy
        musician "...Then I'll be there."
        hide table_left
    hide musician with dissolve
    show cat neutral with moveinbottom
    cat "Meow."
    naomi blush "The show? It was great."
    if flag("pre_musician_event_1"):
        # The flashback during his performance
        naomi troubled "But something strange happened."
        cat "..."
        naomi thinking "I saw a classroom. Everyone had gone home."
        naomi thinking "Someone was practising, and I was listening."
        show cat happy
        cat "Meow."
        naomi troubled "No, I couldn't see who."
        $ write_clue("musician", 2)
    show cat eyeroll
    cat "Meow."
    naomi angry "I am not besotted."
    hide cat with moveoutbottom
    if flag("pre_musician_event_1"):
        naomi blush "(...One person.)"
    naomi relieved "(On Wednesday, everyone will hear our song.)"
    $ musician_event = 2
    if merchant_event == True:
        jump merchant_dance
    else:
        scene bg cafeleft with fade
        naomi sleepy "It's been a long day. I'll head to bed."
        jump evening_time

# Wednesday evening after the show: Hideo doesn't come (called from evening_time)
label musician_cafe_night:
    stop music fadeout 3.0
    scene bg cafeleft with fade
    naomi thinking "(The chairs are out. The poster's up.)"
    naomi happy "(All we need now is Hideo.)"
    window hide
    # "Every seat's taken" or "more than half", depending on the poster
    if flag("musician_poster_cellist"):
        show bg caferight_full
    else:
        show bg caferight_busy
    show cafetableright zorder 3.0
    show kirako happy
    with pushleft
    kirako "How do I look, darling?"
    naomi happy "Ready for a full house!"
    if flag("musician_poster_cellist"):
        show kirako wink
        kirako "Every seat's taken. Every one!"
    else:
        kirako "More than half the seats, and we never even said who's playing!"
    hide kirako with dissolve
    window hide
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    naomi relieved "(I saved the best pudding for him.)"

    # The crowd
    if flag("musician_poster_cellist"):
        show fans zorder 2 with dissolve
        fan "I can't believe he's playing this close to us!"
        fan "Do you think he'll do his cello solo?"
        naomi happy "(They're about to hear something even better.)"
    else:
        # Not his fans: they don't know who's playing
        customer "I wonder what kind of music it is."
        naomi relieved "(They came without knowing. He'll like that.)"
    naomi thinking "(He should be here any minute.)"

    # The wait
    window hide
    show time zorder 4:
        xalign 0.5 yalign 0.5
        ease 1.0 rotate 45
        ease 1.0 rotate -45
        ease 1.0 rotate 0
    pause 3.0
    hide time
    naomi thinking "(Maybe the tram's late.)"
    customer "Shouldn't it have started by now?"
    naomi troubled "(The cream's melting.)"
    show kirako pout zorder 2 with dissolve
    kirako "Naomi dear. It's been an hour."
    if flag("pre_musician_event_1") or flag("musician_before_night_seen"):
        naomi troubled "He said he'd be here."
    else:
        naomi troubled "He said he'd be ready."
    kirako "..."
    hide kirako with dissolve
    menu:
        naomi troubled "(I have to tell them something.)"
        "He'll play another night":
            $ set_flag("musician_night_promised")
            naomi happy "I'm so sorry! He'll play for you another night."
            customer "You promise?"
            naomi relieved "I promise."
            customer "Alright. We'll come back, then."
            naomi troubled "(I should ask him first.)"
        "He isn't coming tonight":
            naomi troubled "He isn't coming tonight. I'm sorry."
            customer "Is he unwell?"
            naomi troubled "I don't know."
            naomi relieved "Please don't be angry with him."
    # They leave a few at a time
    window hide
    if flag("musician_poster_cellist"):
        hide fans with Dissolve(1.0)
        pause 0.5
        show bg caferight_busy with Dissolve(1.0)
        pause 0.5
    show bg caferight_base with Dissolve(1.0)
    pause 0.5
    show bg caferight_empty with Dissolve(1.0)
    pause 1.5

    # After everyone's gone
    show kirako happy with dissolve
    kirako "We'll manage, darling. We always do."
    naomi troubled "But the month's almost over."
    show kirako pout
    kirako "..."
    show kirako happy
    kirako "Sit. You've been standing all night."
    hide kirako with dissolve
    if flag("musician_poster_cellist"):
        naomi troubled "(I should take the poster down.)"
        naomi surprised "(There's something tucked under it. A napkin?)"
        naomi troubled "(It's our song.)"
        if flag("musician_high_note"):
            naomi troubled "(He's crossed out the ending.)"
        else:
            naomi troubled "(The last line's still empty.)"
        naomi thinking "(He came as far as the door.)"
        naomi troubled "('If it helps.')"
        naomi thinking "(...He never said he wanted to.)"
        $ write_note("musician", "Every seat was taken for the cafe night. Hideo didn't come. Found our song under the poster.")
    else:
        # He'd said yes to the conductor for the same night
        show stranger zorder 1 with dissolve:
            xpos 0.0 ypos 0.05 zoom 0.85
        customer "Is it over? I came straight from the Imperial Theatre."
        naomi surprised "The Imperial Theatre? Tonight?"
        customer "The conductor's dinner, for the patrons. That young cellist played for them."
        customer "They say he's been offered a permanent place."
        hide stranger with dissolve
        naomi pain "(Hideo.)"
        if flag("musician_before_night_seen"):
            if flag("musician_said_tonight"):
                naomi thinking "('About tonight.')"
            else:
                naomi thinking "('About Wednesday.')"
            naomi troubled "(He was trying to tell me.)"
        else:
            naomi troubled "(He could have told me.)"
        naomi thinking "(He couldn't say no to them.)"
        naomi troubled "(...He couldn't say no to me, either.)"
        $ write_note("musician", "Hideo didn't come to the cafe night. He was playing at the conductor's dinner.")
    hide pudding with dissolve
    $ set_flag("musician_cafe_night_seen")
    $ cafe_setback()
    return

label musician_9:
    $ story_flags["musician_9_day"] = totaldays
    show cafetableright zorder 3.0
    show musician shy with dissolve:
        xalign 0.5
    musician "..."
    # Not "the usual": she's still hurt
    naomi troubled "Pudding?"
    show musician shy2
    musician "...Please."
    window hide
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    if cafe_customers < 5:
        show musician thinking
        musician "...It's emptier."
        naomi troubled "Word got around."
        show musician shy2
        musician "..."
    naomi thinking "(I had so much to say to him.)"
    naomi troubled "(I missed him.)"
    naomi troubled "..."
    show musician shy
    musician "About Wednesday."
    naomi thinking "(Let him finish.)"

    # His side of it
    if flag("musician_poster_cellist"):
        musician "I was outside. I read the poster."
        show musician shy2
        musician "I couldn't come in as him."
        naomi troubled "I found the napkin."
    else:
        musician "The conductor asked me to play at his dinner."
        show musician shy2
        musician "I'd already said yes to you. I said yes to everyone."
    if flag("musician_high_note"):
        musician "And that ending. It wasn't mine."
    else:
        musician "And I never found the ending."
    naomi troubled "You could have told me."
    show musician shy
    musician "I didn't want to let you down."
    naomi troubled "You did, though."
    show musician shy2
    musician "...I'm sorry."
    naomi thinking "..."
    if flag("musician_night_promised"):
        naomi troubled "I told them you'd play another night. I should have asked you."
    # Her share of it, depending on what she did
    if flag("musician_poster_cellist"):
        naomi troubled "You told me you wanted to play our song."
        naomi troubled "And I put 'the cellist' on the poster."
    elif flag("musician_before_night_seen"):
        naomi troubled "You tried to tell me. And I talked over you."
    else:
        naomi troubled "I never asked if you wanted to."
    naomi troubled "I'm sorry, too."
    show musician shy
    musician "I could have said no."
    naomi relieved "You can, you know. I'd still save you a pudding."
    show musician happy
    musician "..."

    # The offer
    show musician shy
    musician "They've offered me a permanent place."
    if dayofweeknumber == 4:
        musician "They want my answer today."
    else:
        musician "They wanted my answer on Thursday."
    menu:
        naomi thinking "(What should I say?)"
        "You've earned it":
            $ write_note("musician", "Told Hideo he's earned his place in the orchestra. He keeps picking up the shamisen.")
            naomi relieved "You've earned it. Half a year, and they want you for good."
            show musician happy
            musician "...Yeah. They do."
            naomi troubled "(He's smiling. Why doesn't he look happy?)"
            show musician shy2
            musician "I keep picking up the shamisen instead."
            naomi thinking "Then maybe that's your answer."
        "What do you want?":
            $ add_point("musician")
            $ write_note("musician", "Asked Hideo what he wants. To play the shamisen, even if nobody comes.", True)
            naomi thinking "What do you want?"
            show musician surprised
            musician "..."
            show musician troubled
            show screen musician_sign
            musician "I want to play the shamisen."
            musician "Even if nobody comes."
            # Gone before the glitch, even if the player taps quickly
            hide screen musician_sign
            naomi relieved "I'd come."
            image musician glitched2:
                glitch("musician shy")
                pause 0.1
                glitch("musician shy",offset=60,randomkey=None)
                pause 0.1
                glitch("musician shy2")
                pause 0.1
                glitch("musician shy2",offset=60,randomkey=None)
                pause 0.1
                glitch("musician shy2")
                "musician shy2"
            show musician glitched2
            naomi surprised "..."

    # Asking for help, for once
    show musician shy
    musician "I'll have to tell them."
    naomi thinking "Do you want me there?"
    show musician shy2
    musician "...Yes."
    # Three days later Kirako passes on a message (musician_last_chance_today).
    # A theatre visit by the end of that day is musician_9a, after it musician_9b
    musician "Soon. Before I say yes to them instead."
    naomi happy "Then I'll be at the theatre."
    hide pudding with dissolve
    naomi relieved "(He finished his pudding.)"
    naomi smirk "The usual, next time?"
    show musician happy
    musician "...The usual."
    hide musician with dissolve
    return

label musician_9a:
    show musician shy2:
        xalign 0.5
    if flag("musician_last_chance"):
        musician "...I thought you weren't coming."
        naomi troubled "I'm late. I'm sorry."
    else:
        musician "...You came."
        naomi relieved "I said I would, didn't I?"
    show musician shy
    musician "He's waiting for me."
    hide musician with dissolve
    stop music fadeout 3.0

    # Up the stairs, as in musician_5
    show bg imperial theatre:
        xalign 0.0 yalign 0.0 zoom 2.0
    # The conductor
    show stranger:
        xpos 0.2 ypos 0.05 zoom 1.0
    show musician shy:
        xalign 0.2
    with Fade(1.0,1.0,1.0)
    if not flag("musician_missing_seen"):
        naomi thinking "(So this is the conductor.)"
    conductor "Half a year ago, you could barely hold the bow."
    conductor "I've never been so sure of anyone. So, what's your answer?"
    show musician shy2
    musician "..."
    menu:
        naomi troubled "(He's gone quiet.)"
        "Speak up for him":
            $ write_note("musician", "Told the conductor what Hideo wants. He said he'd have liked to hear it from Hideo.")
            naomi troubled "He wants to play the shamisen, sir."
            conductor "Is that so?"
            show musician shy
            musician "...Yeah."
            conductor "I'd have liked to hear it from you."
            show musician shy2
            musician "...I'm sorry."
        "Let him speak":
            $ add_point("musician")
            $ write_note("musician", "The conductor wanted Hideo's answer. Let him give it himself. He said no.", True)
            naomi thinking "(He can do this.)"
            window hide
            pause
            show musician troubled
            show screen musician_sign(370, 340)
            musician "No."
            conductor "No?"
            musician "I'm grateful. But I only took up the cello because people came."
            musician "I want to play the shamisen."
    conductor "You won't fill a hall with a shamisen."
    show musician troubled
    musician "I don't need a hall."
    conductor "..."
    conductor "I can't hold the place for you."
    show musician shy
    musician "I know."
    conductor "Then I'm sorry to lose you, Hideo."

    # Back down to the fans: what it costs him
    hide stranger
    hide musician
    show bg imperial theatre:
        xalign 0.5 yalign 0.5 zoom 1.0
    show fans_less
    show fans
    show musician shy:
        xalign 0.5
    with Fade(1.0,1.0,1.0)
    fan "Is it true? You're leaving?"
    fan "No more cello?"
    show musician shy2
    musician "...I'm sorry."
    fan "But we came all this way..."
    hide fans with dissolve
    pause 2.0
    hide fans_less with dissolve
    naomi troubled "(They're leaving.)"
    show musician shy:
        xalign 0.5 zoom 1.0
    musician "My hands won't stop shaking."
    naomi relieved "Here."
    show musician surprised
    musician "..."
    naomi blush "(His fingertips are so rough. All those hours of playing.)"
    naomi relieved "You said no."
    show musician happy
    musician "...I said no."
    naomi blush "(I'm still holding his hand.)"

    # Back at the cafe
    $ encounters["musician"] += 1
    $ set_flag("pre_musician_event_2")
    $ story_flags["musician_answer_day"] = totaldays
    play music "<from 1 to 79.5>spring.mp3" fadein 3 loop
    scene bg caferight
    show cafetableright zorder 3.0
    show musician shy:
        xalign 0.5
    with Fade(2.0,2.0,2.0)
    naomi happy "Pudding first."
    window hide
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    show musician happy
    musician "It tastes better than usual."
    show musician shy
    musician "I want to play here. If you'll still have me."
    naomi thinking "You don't have to make up for Wednesday."
    musician "I'm not."
    show musician troubled
    musician "I want to."
    naomi blush "..."
    naomi happy "Then it's yours, whenever you're ready."
    show musician glitched
    musician "Thank you. For waiting for me."
    show bg caferight as cutscene_copy at atl_dizzy
    if persistent.haptics_enabled:
        $ renpy.vibrate(0.5)
    naomi pain "Ah!" with vpunch
    show musician surprised
    musician "Are you alright?"
    naomi troubled "...I think so."
    show musician shy
    $ concert_days = musician_concert_days()
    if concert_days == 1:
        musician "Give me until tomorrow. The song still needs its ending."
        naomi relieved "Tomorrow, then."
    else:
        musician "Give me until the thirtieth. The song still needs its ending."
        naomi relieved "[concert_days] days, then."
    $ mark_calendar("cafe_concert", musician_concert_date())
    hide musician
    hide pudding
    with dissolve

    # The new poster
    show kirako happy with dissolve
    kirako "He looks happy, for a boy who's just lost his job."
    if concert_days == 1:
        naomi happy "He wants to play here. Tomorrow night."
    else:
        naomi happy "He wants to play here. On the thirtieth."
    show kirako pout
    if musician_concert_date() == LAST_DAY:
        # Settled on the 30th: no concert, he plays on the last evening
        kirako "Tomorrow? There's no time for a poster!"
        naomi relieved "(I don't think he'll mind.)"
    else:
        kirako "And what do we put on the poster this time?"
        naomi relieved "Just 'Hideo'."
        show kirako happy
        kirako "That'll do nicely."

    # Not returning to imperial_theatre, so drop its return address
    $ renpy.pop_call()
    # Deduct timeslot and check if morning or afternoon
    $ timeslot -= 1
    # On weekends, back to the weekend menu
    if dayofweeknumber > 5:
        return
    if timeslot >= 1:
        jump cafe_afternoon
    jump cafe_evening

# ============================================
# HE STAYS THE CELLIST
# ============================================
# Naomi didn't come, even after Kirako's message, so he said yes.
# Flag: musician_stays_cellist. The route goes on to the concert, and with
# 6 points or more to a relationship ending, but never the real-world ending.

# At the theatre
label musician_9b:
    ticketer "Haven't you heard? Hideo's joined the orchestra for good."
    naomi surprised "He said yes?"
    show musician shy2 with dissolve:
        xalign 0.5
    musician "...You came."
    naomi troubled "I'm late, aren't I?"
    call musician_9b_talk
    $ encounters["musician"] += 1
    return

# At the cafe, if she never went back to the theatre
label musician_10:
    show cafetableright zorder 3.0
    show musician shy2 with dissolve:
        xalign 0.5
    musician "...Naomi."
    naomi troubled "I didn't come, did I?"
    call musician_9b_talk
    return

# On the last morning, if she hasn't seen him since
label musician_9b_last_day:
    show musician shy2 with dissolve:
        xalign 0.5
    musician "...Naomi."
    naomi troubled "I didn't come, did I?"
    call musician_9b_talk
    $ encounters["musician"] += 1
    return

label musician_9b_talk:
    $ set_flag("musician_stays_cellist")
    $ story_flags["musician_answer_day"] = totaldays
    $ write_note("musician", "Didn't go to the theatre in time. Hideo said yes to the orchestra.")
    show musician shy
    musician "They needed an answer. I said yes."
    naomi thinking "Are you happy?"
    show musician happy
    musician "...Yeah. They are."
    naomi troubled "(That's not what I asked.)"
    show musician shy
    $ concert_days = musician_concert_days()
    if concert_days <= 0:
        musician "I can play at the cafe. Tonight."
    else:
        if concert_days == 1:
            musician "I can play at the cafe. Tomorrow night."
        else:
            musician "I can play at the cafe. On the thirtieth."
        $ mark_calendar("cafe_concert", musician_concert_date())
    naomi surprised "You'd come back?"
    show musician troubled
    musician "I owe you a night."
    naomi thinking "Will you play the shamisen?"
    show musician shy2
    musician "They'll want the cello."
    show musician shy
    musician "It'll help, won't it?"
    naomi troubled "..."
    naomi relieved "It will. Thank you, Hideo."
    $ cafe_boom()
    hide musician with dissolve
    return

label musician_11:    
    show musician shy2:
        xalign 0.5
    show cafetableright zorder 3.0
    if flag("musician_stays_cellist"):
        naomi happy "How's the orchestra?"
        show musician shy
        musician "...Loud."
        naomi smirk "And you?"
        show musician shy2
        musician "..."
        show musician shy
        if dayofweeknumber == 7:
            musician "Are you free this evening?"
            naomi surprised "This evening?"
        else:
            musician "Are you free this Sunday evening?"
            naomi surprised "This Sunday?"
        musician "There's somewhere I want to go."
        show musician happy
        musician "It's quiet there."
        jump musician_11_date
    # He's left the orchestra: no pressure to perform any more
    naomi happy "The usual?"
    show musician happy
    musician "The usual."
    window hide
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    naomi relieved "(He's taking his time with it today.)"
    naomi thinking "No rehearsal to run to?"
    musician "No rehearsal."
    show musician shy
    musician "I played all I want. Just to play."
    naomi relieved "How was it?"
    show musician shy2
    musician "...I got it wrong. A lot."
    show musician happy
    musician "It was nice."
    naomi relieved "(I've never seen him this relaxed.)"
    naomi happy "And our song?"
    show musician shy
    if flag("musician_high_note"):
        musician "I took out the high note."
        naomi thinking "What's there now?"
        show musician shy2
        musician "...Nothing yet."
    else:
        musician "I've tried eleven endings."
        naomi thinking "And?"
        show musician shy2
        musician "...They all sound like someone else's."
    # The tower, from before he was the cellist
    show musician thinking
    musician "There's a place I used to go. Before the cello."
    naomi thinking "A place?"
    show musician shy
    musician "High up. You can see the whole city."
    musician "I always came down with a new song."
    show musician shy2
    if dayofweeknumber == 7:
        musician "I was going to go this evening."
    else:
        musician "I was going to go this Sunday evening."
    show musician shy
    musician "...Would you like to come?"
    naomi happy "I'd love to."
    show musician happy
    musician "When you're there, hum that part again for me."
    hide musician
    hide pudding
    with dissolve
    naomi surprised "(Wait.)"
    naomi blush "(Was that a date?)"
    jump musician_11_end

# He stays the cellist
label musician_11_date:
    musician "Will you come with me?"
    naomi happy "Sure, I'd love to."
    musician "I'll pick you up at the cafe."
    naomi blush "(It sounds like he's asking me out on a date!)"
    naomi blush "Alright."
    musician "See you then."
    hide musician with dissolve

label musician_11_end:
    # Hint: the kimono for the tower (dress_modern). Sunday morning hints again
    if "dress_modern" in wardrobe_dress:
        naomi happy "(I have just the kimono for it.)"
    elif dayofweeknumber == 7 and timeslot == 1:
        # It's this evening, so there's no time left to shop
        naomi troubled "(And I have nothing nice to wear...)"
    else:
        naomi troubled "(What should I wear?)"
        naomi thinking "(I should look for a kimono at the department store. Something artistic. He'd like that.)"
    $ guy_display = False
    $ musician_event = 3
    $ mark_calendar("hideo_date", next_date(7))
    # check_cafe_visits has already raised the count (to 12)
    return

# The evening of the last Sunday (or the 29th or 30th): he comes to ask her
# himself, whatever's on the menu, so nobody misses the tower.
# Goes straight on to musician_tower
label musician_11_visit:
    $ encounters["musician"] += 1
    show musician shy with dissolve:
        xalign 0.5
    musician "Naomi."
    naomi surprised "Hideo?"
    show musician shy2
    musician "There's a place I used to go. Before the cello."
    show musician shy
    musician "I'm going now. ...Would you like to come?"
    naomi blush "I'd love to."
    show musician happy
    musician "I'll wait."
    hide musician with dissolve
    $ musician_event = 3
    return

label musician_tower:
    $ story_flags["musician_8_day"] = totaldays
    # Pickup at cafe
    scene bg cafeleft with dissolve
    show table_left zorder 2.0:
        xalign 1.0 yalign 1.0 zoom 0.5
    show kirako happy with dissolve
    kirako "Hideo's waiting for you, dear."
    naomi blush "I- I'll be right there."
    if naomi_dress == "dress_modern":
        show kirako wink
        kirako "Perfect dress for an evening date."
        naomi blush "..."
    else:
        show kirako angry
        kirako "You're not wearing that to a date, are you? Go change!"
        naomi blush "I'll go change."
        show kirako happy
        kirako "Good girl."
    show kirako wink
    kirako "I'll leave you both to it."
    show kirako happy
    hide kirako with dissolve
    hide table_left
    menu:
        "Change clothes":
            naomi thinking "I'll change clothes quickly."
            window hide
            show screen wardrobe
            naomi happy "I'm ready."
        "Meet Hideo":
            naomi happy "I'm ready."
    show bg caferight
    show cafetableright zorder 3.0
    show musician shy:
        xalign 0.5
    with pushleft
    musician "Hey..."
    if naomi_dress == "dress_modern":
        show musician surprised
        musician "..."
        naomi troubled "Is it too much?"
        show musician shy2
        musician "No."
        musician "...I forgot what I was going to say."
        naomi blush "..."
        if get_stage("musician") >= 2:
            naomi blush "The print reminded me of you."
            naomi smirk "Bold and artistic."
            musician "...That's not me."
            naomi happy "It is when you play."
            show musician shy
            musician "..."
    else:
        naomi relieved "Sorry. I made you wait."
        show musician shy2
        musician "It's nice. Waiting for someone."
        naomi blush "..."
    show musician shy2
    musician "Shall we go?"
    naomi happy "Yes, let's go!"
    # At Ryounkaku
    hide musician
    hide cafetableright
    hide bg caferight
    window hide
    show bg ryounkaku:
        matrixcolor SaturationMatrix(1.2)
    show musician shy2:
        xalign 0.9 matrixcolor BrightnessMatrix(-0.1)
    with fade
    pause
    naomi surprised "You can see the whole city!"
    show musician shy
    musician "..."
    naomi blush "(He isn't looking at the city.)"
    naomi smirk "You're missing the sunset."
    show musician shy2
    musician "...I've seen it before."
    naomi blush "..."
    window hide
    pause
    if flag("musician_stays_cellist"):
        jump musician_tower_cellist
    # They finish the song together. Everyone sees this, whatever she's wearing
    naomi thinking "Is this where you wrote your songs?"
    show musician happy:
        zoom 1.0
    musician "Yeah. I feel free up here."
    show musician happy:
        easein 0.5 xalign 0.5 zoom 1.0
    musician "Like when it's just me and the shamisen."
    naomi thinking "What does that feel like?"
    show musician thinking
    musician "..."
    show musician happy:
        zoom 1.0 yalign 0.0
        easeout 1.5 zoom 2.0 yalign 0.2
    musician "Here. Try it."
    naomi surprised "Me? I don't even know how to hold it."
    musician "Like this."
    window hide
    # Cutscene: goes straight to the flashback, and the glitch comes after, like Yujiro's dance
    show musician_cutscene_2:
        zoom 1.25 xalign 1.0 yalign 0.0
    with Fade(2.0,0.5,0.5)
    # Starts close on the two of them, then zooms out to the whole picture
    show musician_cutscene_2:
        ease 5.0 zoom 1.0
    pause
    naomi blush "(I can hear him breathing.)"
    naomi blush "(Those rough fingertips again.)"
    # In musician_9a it was his hands that shook, and she said "Here."
    musician "Your hands are shaking."
    naomi blush "It's cold up here."
    musician "...Here."
    naomi blush "(He's moved closer.)"
    musician "That part. Could you hum it again?"
    naomi sleepy "Hm, hm-hm..."
    if story_flags.get("song_next") == "rise":
        naomi relieved "(It rises, just like we wrote it.)"
    else:
        naomi relieved "(It rests, just like we wrote it.)"
    naomi thinking "(And this is where it always stops.)"
    window hide
    pause
    naomi surprised "(...It didn't stop.)"
    musician "That's it. That's the ending."
    naomi surprised "Was that you, or me?"
    musician "...I don't know."
    if flag("musician_high_note"):
        naomi relieved "No high note."
        musician "It doesn't need one."
    else:
        naomi relieved "So that's your way."
        musician "...Ours."
    naomi blush "...You can let go now."
    musician "...In a minute."
    naomi blush "..."
    if relationship_points["musician"] >= 6:
        # What he said in musician_4
        musician "Nobody came to hear the shamisen."
        # musician_ending_irl quotes this line
        musician "...You listened."
        naomi blush "..."
    else:
        musician "Thank you. For coming."
        naomi relieved "Thank you for asking me."
    naomi thinking "(That ending...)"
    window hide
    $ day_display = False

    # Flashback: the music room again. The ending was hers, and she never said so.
    # The song stays unfinished there (see musician_last_evening). His name, and that
    # they were classmates, wait for musician_ending_irl
    scene black with Pixellate(2.0, 5)
    show text "{color=#ffffff}Late sun on the floor. Rows of empty chairs.{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}My school bag at my feet. I stay every day, to listen.{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    # The hint that the real world is modern
    show text "{color=#ffffff}My phone lights up. 'Are you coming home?'{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}I turn it face down.{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}I know those hands. Rough at the fingertips.{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}The same few notes. They stop where they always stop.{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}I hum what comes next, under my breath.{/color}":
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'What was that?'{/color}":
        xalign 0.7 yalign 0.4
    with dissolve
    pause
    show text "{color=#ffffff}...Nothing. Play it again.{/color}":
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}He smiles. He always does, when I ask for more.{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    hide text with dissolve

    # Back at the tower
    $ day_display = True
    show bg ryounkaku:
        matrixcolor SaturationMatrix(1.2)
    show musician happy zorder 1:
        xalign 0.5 zoom 2.0 yalign 0.2 matrixcolor BrightnessMatrix(-0.1)
    with Fade(0.5, 0.0, 1.0)
    image musician glitched5:
        glitch("musician happy")
        pause 0.1
        glitch("musician happy",offset=60,randomkey=None)
        pause 0.1
        glitch("musician happy")
        pause 0.1
        "musician happy"
    show musician glitched5:
        xalign 0.5 zoom 2.0 yalign 0.2 matrixcolor BrightnessMatrix(-0.1)
    show bg ryounkaku as cutscene_copy at atl_dizzy
    if persistent.haptics_enabled:
        $ renpy.vibrate(0.5)
    naomi pain "(Ah!)" with vpunch
    hide cutscene_copy
    show musician surprised:
        xalign 0.5 zoom 2.0 yalign 0.2 matrixcolor BrightnessMatrix(-0.1)
    $ musician_dream = True
    musician "Naomi?"
    naomi pain "I'm fine."
    if flag("pre_musician_event_1"):
        naomi troubled "(That classroom again...)"
    else:
        naomi troubled "(A classroom...?)"
    naomi thinking "(I used to go there. Every day.)"
    show musician troubled:
        zoom 2.0 yalign 0.2
        easein 1.0 zoom 1.5 yalign 0.15
    musician "You look pale."
    musician "I'll take you home."
    naomi blush "(He holds my hand the whole way down.)"
    # Back home
    hide bg ryounkaku
    hide musician
    show bg bedroom
    with fade
    show cat neutral with moveinbottom
    cat "Meow."
    naomi relieved "Hey there, I'm alright."
    naomi relieved "I just had a dizzy spell."
    show cat eyeroll
    cat "Meow."
    naomi troubled "Yeah, it's been getting more frequent lately."
    naomi thinking "Along with a nagging feeling that I'm forgetting something..."
    # The flashback at the tower
    show cat neutral
    cat "..."
    if flag("pre_musician_event_1"):
        naomi thinking "I saw that classroom again."
    else:
        naomi thinking "I saw a classroom. Everyone had gone home."
    naomi thinking "My school bag was there. I'd stayed behind to listen."
    naomi troubled "The song stopped where it always does. And I hummed the ending."
    naomi surprised "Our ending. The one we only found tonight."
    show cat happy
    cat "Meow."
    naomi troubled "No, I couldn't see who was playing."
    naomi thinking "But I knew his hands."
    $ write_clue("musician", 3)
    show cat eyeroll
    cat "Meow."
    naomi blush "Lots of people have rough fingertips."
    hide cat with moveoutbottom
    naomi blush "(He was so close...)"
    $ write_note("musician", "Went up the tower with Hideo. Our song has an ending now.")
    $ musician_ending = True
    $ musician_event = False
    call screen bedroom

# He stays the cellist: the shamisen stays on his back, so there's
# no cutscene, no dizzy spell and no dream
label musician_tower_cellist:
    # Without zoom 1.0 here he shrinks to half size
    show musician happy:
        zoom 1.0
        easein 0.5 xalign 0.5
    musician "Nobody knows me up here."
    naomi happy "I do."
    musician "...Yeah. You do."
    naomi thinking "You still carry it."
    show musician shy2
    musician "...It's out of tune."
    window hide
    pause
    if relationship_points["musician"] >= 6:
        show musician shy
        musician "I like it here."
        show musician shy2
        musician "With you."
        naomi blush "...Me too."
    show musician shy
    musician "It's getting dark."
    musician "Let's head back."
    # Back home
    hide bg ryounkaku
    hide musician
    show bg bedroom
    with fade
    show cat neutral with moveinbottom
    cat "Meow."
    naomi relieved "Hey there, I'm back home."
    naomi thinking "He carries it everywhere. But he doesn't play it."
    show cat eyeroll
    cat "Meow."
    hide cat with moveoutbottom
    naomi troubled "(I almost asked him to.)"
    $ write_note("musician", "Went up the tower with Hideo. He carries his shamisen everywhere, but it's out of tune.")
    $ musician_ending = True
    $ musician_event = False
    call screen bedroom

# ============================================
# THE CONCERT, TUESDAY THE 30TH
# ============================================
# Called from evening_time. Everyone on his route sees it, whoever she spends
# the last day with. The last evening is musician_last_evening.
label musician_12:
    $ set_flag("musician_cafe_show_seen")
    $ story_flags["musician_cafe_show_day"] = totaldays
    if flag("musician_stays_cellist"):
        jump musician_12_cellist
    stop music fadeout 3.0
    # Some seats are empty: he gave up his fans to be here
    scene bg caferight_busy
    show cafetableright zorder 3.0
    show musician shy:
        xalign 0.7 zoom 1.0 yalign 0.5
    with Fade(2.0,0.5,0.5)
    naomi thinking "(Not every seat's taken.)"
    show kirako happy with dissolve:
        xalign 0.2
    kirako "Shall we wait for a few more, dear?"
    show musician happy
    musician "No. This is plenty."
    hide kirako
    hide musician
    show fans_less
    with dissolve
    fan "Is this it? The shamisen?"
    if flag("musician_fan_wrote_down"):
        naomi surprised "(It's the one who wrote it down!)"
    elif flag("musician_shamisen_told"):
        naomi surprised "(It's the one from the theatre!)"
    # TODO: play the shamisen recording here, once there is one
    show musician shy2:
        xalign 0.85 zoom 0.6 yalign 0.6
    with dissolve
    window hide
    pause
    naomi relieved "(There's our song.)"
    if story_flags.get("song_next") == "rise":
        naomi relieved "(Here's where it rises.)"
    else:
        naomi relieved "(Here's where it rests.)"
    naomi blush "(And the ending. Ours.)"
    window hide
    pause
    naomi surprised "(Nobody's moving.)"
    fan "...Can he play it again?"

    # After closing
    scene bg caferight_empty
    show cafetableright zorder 3.0
    show musician shy:
        xalign 0.5 zoom 1.0 yalign 0.5
    with Fade(2.0,0.5,0.5)
    show musician shy2
    musician "...They listened."
    naomi relieved "So did I."
    naomi thinking "Are you happy?"
    # On the cellist path he answers "...Yeah. They are." (musician_9b_talk)
    show musician happy
    musician "...Yeah. I am."
    naomi blush "(His hands aren't shaking.)"

# The end of the 30th, on both paths. The game goes on to the last day
label musician_12_goodnight:
    if relationship_points["musician"] >= 6:
        show musician shy2
        musician "Tomorrow's your last day."
        show musician shy
        musician "Will you meet me here? In the evening."
        naomi blush "Just us?"
        show musician shy2
        musician "...Just us."
        # The seat (musician_last_evening) or the ticket (musician_ending_cellist)
        show musician shy
        musician "There's something I've saved for you."
        naomi thinking "What is it?"
        show musician happy
        musician "...You'll see."
        naomi blush "..."
    else:
        naomi relieved "The usual, tomorrow?"
        show musician happy
        musician "The usual."
    hide musician with dissolve

# Back in her room after the concert, on both paths. Also jumped to from
# musician_ending_cellist_leaves. No points
label musician_12_maachan:
    scene bg bedroom with fade
    show cat neutral with moveinbottom
    cat "Meow."
    if flag("musician_stays_cellist"):
        naomi relieved "Every seat was taken. They queued down to the tram stop!"
        show cat happy
        cat "Meow."
        naomi troubled "He was wonderful. Everyone said so."
        show cat neutral
        cat "..."
        naomi thinking "I kept waiting for our song."
        show cat eyeroll
        cat "Meow."
        naomi troubled "I know. He never said he'd play it."
        if relationship_points["musician"] >= 6:
            naomi thinking "I could have asked him to."
            naomi troubled "...I always think of that afterwards."
            naomi blush "But he says he's saved something for me."
        else:
            naomi troubled "And I'd saved him a pudding."
            if flag("musician_gave_ticket"):
                naomi thinking "He gave me a ticket. I didn't tell him I can't go."
    else:
        naomi relieved "There were empty seats. He didn't mind."
        naomi happy "And then nobody wanted to leave!"
        show cat happy
        cat "Meow."
        naomi relieved "Someone asked if he could play it again."
        # What she said in the flashback at the tower
        naomi thinking "...I used to say that. In that classroom."
        show cat neutral
        cat "..."
        naomi thinking "The song would stop, and I'd ask for it again."
        naomi troubled "It didn't stop tonight. But I was still waiting for it to."
        if relationship_points["musician"] >= 6:
            naomi blush "He says he's saved something for me. Tomorrow evening."
            show cat eyeroll
            cat "Meow."
            naomi angry "I am not counting the hours."
    show cat neutral
    naomi thinking "One more day, Maachan."
    cat "Meow."
    hide cat with moveoutbottom
    naomi relieved "Goodnight to you too."
    return

# ============================================
# THE LAST EVENING, WEDNESDAY THE 31ST
# ============================================
# Jumped to from next_morning, if she spends the last day with Hideo.
# If he only left the orchestra on the 30th there was no concert, so this is
# the first time he plays the finished song.
label musician_last_evening:
    if flag("musician_stays_cellist"):
        jump musician_last_evening_cellist
    if not flag("musician_cafe_show_seen"):
        naomi thinking "(Hideo's song should be ready tonight.)"
    elif relationship_points["musician"] >= 6:
        naomi blush "(Hideo said he's saved something for me.)"
    else:
        naomi relieved "(Hideo will be in for the usual tonight.)"
    stop music fadeout 3.0
    window hide
    pause 1.0
    # last_day_goodbyes has already set up the cafe
    show musician shy with dissolve:
        xalign 0.5 zoom 1.0 yalign 0.5

    # Fewer than 6 points
    if relationship_points["musician"] < 6:
        if flag("musician_cafe_show_seen"):
            naomi happy "The usual?"
            show musician happy
            musician "The usual."
            window hide
            show pudding zorder 3.0:
                xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
                easein 1.0 ypos 0.7 zpos 0
            pause
            # He gave up his fans with the orchestra
            naomi thinking "It's quiet without your fans."
            show musician shy2
            musician "..."
            show musician happy
            musician "I can hear the spoon."
            naomi relieved "(I've never seen him eat so slowly.)"
            hide pudding with dissolve
        else:
            naomi relieved "(It's only Kirako and me tonight.)"
            # TODO: the shamisen recording
            show musician shy2
            window hide
            pause
            naomi relieved "(There's our song.)"
            naomi relieved "(And the ending. Ours.)"
        jump musician_ending

    # 6 points or more: he plays for one person
    naomi thinking "(He's left the chairs out.)"
    musician "I saved this seat for you."
    naomi smirk "They're all empty, Hideo."
    show musician shy2
    musician "...This one's closer."
    naomi blush "..."
    show musician shy
    if flag("musician_cafe_show_seen"):
        musician "Last night was for everyone."
    else:
        musician "I didn't tell anyone else."
    show musician shy2
    musician "Tonight's for one person."
    # TODO: the shamisen recording
    window hide
    pause
    naomi thinking "(Rows of empty chairs. And the same few notes...)"
    show musician shy
    musician "Someone used to listen when I practised. After school."
    naomi thinking "Who?"
    show musician shy2
    musician "It was never finished. She always asked for the rest."
    show bg caferight_empty as cutscene_copy at atl_dizzy
    if persistent.haptics_enabled:
        $ renpy.vibrate(0.5)
    naomi pain "(Late sun on the floor...)" with vpunch
    naomi surprised "(...That was me.)"
    show musician troubled
    musician "It's finished now."
    jump musician_ending_irl

# He stays the cellist: his concert was last night
label musician_last_evening_cellist:
    if relationship_points["musician"] < 6:
        naomi troubled "(Hideo left with the orchestra last night.)"
        show kirako pout with moveinleft
        jump musician_ending_cellist_home
    naomi thinking "(My train isn't for a few hours.)"
    naomi blush "(Hideo said he's saved something for me.)"
    stop music fadeout 3.0
    window hide
    pause 1.0
    show musician shy with dissolve:
        xalign 0.5 zoom 1.0 yalign 0.5
    jump musician_ending_cellist

# ============================================
# THE CONCERT, IF HE STAYS THE CELLIST
# ============================================
# On the 30th. If he only gave his answer on the 30th or 31st, it's on the 31st
# and goes straight on to the ending.
label musician_12_cellist:
    stop music fadeout 3.0
    scene bg caferight_full
    show musician shy2:
        xalign 0.85 zoom 0.6 yalign 0.6
    show fans
    show cafetableright zorder 2.0
    with Fade(2.0,0.5,0.5)
    fan "One pudding please!"
    naomi happy "Coming right up!"
    show kirako happy with dissolve
    kirako "They're queueing down to the tram stop!"
    naomi surprised "I'll need more pudding."
    hide kirako with dissolve
    fan "Shh! He's starting!"
    play music "<from 246>cello.mp3" fadein 3
    show musician troubled:
        xalign 0.85 zoom 0.6 yalign 0.6
    window hide
    pause
    naomi relieved "(He came.)"
    naomi happy "(He's wonderful.)"
    naomi troubled "(It isn't our song.)"
    fan "Bravo! Hideo-sama!"
    fan "Encore!"
    naomi happy "Bravo, Hideo!"
    show musician happy:
        xalign 0.85 zoom 0.6 yalign 0.6
    musician "Thank you for listening."
    stop music fadeout 5.0

    # After closing
    scene bg caferight_empty
    show cafetableright zorder 3.0
    show musician shy:
        xalign 0.5 zoom 1.0 yalign 0.5
    with Fade(2.0,0.5,0.5)
    if relationship_points["musician"] < 6:
        jump musician_ending_cellist_leaves
    if calendar_today() == LAST_DAY:
        jump musician_ending_cellist
    jump musician_12_goodnight

# 6 points or more: they're together, but the song is never finished,
# so nothing wakes her up
label musician_ending_cellist:
    naomi relieved "I saved you a pudding."
    window hide
    show pudding zorder 3.0:
        xalign 0.5 ypos 0.9 zpos 400 zoom 0.5
        easein 1.0 ypos 0.7 zpos 0
    pause
    show musician happy
    musician "..."
    show musician shy
    if story_flags.get("musician_cafe_show_day") == totaldays:
        musician "I kept looking for you. While I was playing."
    else:
        musician "Last night. I kept looking for you."
    naomi blush "I was right here."
    show musician shy2
    musician "I know. After that, I was only playing for you."
    naomi blush "..."
    show musician shy
    musician "Kirako said you're leaving."
    naomi troubled "My train's tonight."
    show musician troubled
    musician "..."

    # The ticket: his version of Yujiro's contract (merchant_final_not)
    hide pudding with dissolve
    show musician shy2
    musician "I saved this for you."
    window hide
    show ticket_front_new zorder 4:
        xalign 0.6 yalign 0.6 zpos 0 zoom 0.5
        easein 1.0 xalign 0.5 yalign 0.7 zpos 400 zoom 1.0
    pause
    naomi surprised "The front row? Which night is it for?"
    show musician shy
    musician "...Every night."
    naomi smirk "That's a lot of nights, Hideo."
    naomi troubled "(And I won't be here for any of them.)"
    show musician troubled
    musician "I want you there. Not just to listen."
    naomi blush "..."
    # She decides to stay. The door and the street are from last_day_breakfast
    naomi thinking "(Home. The door. The street.)"
    naomi troubled "(I still can't picture any of it.)"
    naomi relieved "(But I can picture that seat.)"
    window hide
    pause
    naomi thinking "(He hasn't let go of the ticket.)"
    naomi blush "(Neither have I.)"
    show musician shy
    musician "Your train..."
    naomi happy "It can go without me."
    show musician happy
    window hide
    pause
    naomi smirk "I've already said goodbye to everyone, you know."
    show musician shy2
    musician "...Say good morning tomorrow."
    hide ticket_front_new with dissolve

    # Their song is still unfinished
    naomi thinking "(His other hand is tapping on the table.)"
    naomi relieved "That's our song."
    show musician shy2
    musician "...It never got its ending."
    naomi happy "We have time."
    show musician happy
    musician "...Yeah. We do."
    naomi happy "(The cafe is full. And I have Hideo.)"
    # Hint at musician_ending_irl: she always knew how the song ends
    naomi thinking "(That song... I know how it ends. Don't I?)"
    naomi troubled "(...It's gone.)"
    naomi relieved "If this is a dream, let me hear a little more."
    $ day_display = False
    window hide
    scene black with Fade(2.0,0.5,0.5)
    call notebook_ending("musician")
    show text "{color=#ffffff}Sweet dreams.{/color}" zorder 11:
        xalign 0.5 yalign 0.5
    with Fade(2.0,0.5,0.5)
    pause
    $ renpy.full_restart()

# Fewer than 6 points: he leaves after the concert
label musician_ending_cellist_leaves:
    musician "The orchestra's waiting for me."
    naomi relieved "The usual, next time?"
    show musician shy2
    musician "...If I can."
    # The ticket. She finds the notes on the back on the last day
    show musician shy
    musician "This is for you."
    window hide
    show ticket_front_new zorder 4:
        xalign 0.6 yalign 0.6 zpos 0 zoom 0.5
        easein 1.0 xalign 0.5 yalign 0.7 zpos 400 zoom 1.0
    pause
    $ inventory.update({"ticket_front_new":["Ticket for a seat in the front. Hideo gave it to me."]})
    $ set_flag("musician_gave_ticket")
    naomi surprised "The front row?"
    show musician shy2
    musician "Our next concert. It's in a month."
    naomi troubled "(I'll be gone by then.)"
    naomi relieved "...Thank you, Hideo."
    show musician happy
    musician "..."
    hide ticket_front_new
    hide musician
    with dissolve
    show kirako happy with moveinleft:
        xalign 0.5
    kirako "We've never had a night like it!"
    # On the 30th, the rest waits for the last day
    if calendar_today() < LAST_DAY:
        hide kirako with moveoutleft
        jump musician_12_maachan

# Jumped to from musician_last_evening_cellist too. Under 6 points, she goes home
label musician_ending_cellist_home:
    # Without the zoom she shrinks
    show kirako pout:
        zoom 1.0 xalign 0.5
    kirako "I don't know how I'll manage all this alone."
    naomi relieved "Everyone will be back for the pudding."
    show kirako happy
    kirako "They'd better be. I've never sold so much of it!"
    naomi relieved "(The cafe's going to be all right.)"
    call going_home("musician")

label musician_ending_irl:
    image musician glitched4:
        glitch("musician troubled")
        pause 0.1
        glitch("musician troubled",offset=60,randomkey=None)
        pause 0.1
        glitch("musician troubled")
        pause 0.1
        "musician troubled"
    show musician glitched4
    musician "Come back, Naomi."
    naomi sleepy "(This song...)"

    # Waking sequence (same shape as merchant_final_irl)
    $ day_display = False
    hide cafetableright
    hide cutscene_copy
    hide musician
    hide bg
    show black1:
        xalign 0.5 yalign 1.0 #full close
    show black2:
        xalign 0.5 yalign 0.0 #full close
    window hide
    with Pixellate(2.0,5)
    show text "{color=#ffffff}The same few notes...{/color}":
        xalign 0.5 yalign 0.8
    pause
    show text "{color=#ffffff}Late sun on the floor. Rows of empty chairs.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}A classmate who seemed aloof, until one day.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'The pudding's the same either way.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}I'd dropped his cherry. He only smiled.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}I started staying behind to hear him play.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'Sorry. It's not finished.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}Don't stop. I want to hear the rest.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'Nobody comes to hear this.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    # What he said at the tower (musician_tower)
    show text "{color=#ffffff}'...You listened.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}All these years later, I still go to hear him.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    # The ending she hummed in the tower flashback
    show text "{color=#ffffff}That song never got an ending.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}I knew how it went. I never told him.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    # Just before the accident. Pays off in "He saved me a spot."
    show text "{color=#ffffff}'I saved you a seat. For tomorrow.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}This time, I was going to tell him.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}I never got there.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}What was his name?{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    # How he told her in musician_0
    show text "{color=#ffffff}'...Hideo.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    hide text with dissolve

    # Hospital scene. The text has an outline because his sprite leaves the pale wall showing
    show bg irl
    show black1 zorder 2:
        xalign 0.5 yalign 1.0 #full close
        easein 3.5 yalign 1.3 #part open
        pause 0.5
        easeout 2.5 yalign 3.5 #full open
    show black2 zorder 2:
        xalign 0.5 yalign 0.0 #full close
        easein 3.5 yalign -0.3 #part open
        pause 0.5
        easeout 2.5 yalign -2.5 #full open
    show musician shy2 zorder 1:
        zoom 2.0 yalign 0.0 xalign 0.1 xzoom -1.0
    show expression Text("Hideo...", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.5 yalign 0.8
    pause
    hide black1
    hide black2
    hide text
    show musician surprised:
        zoom 2.0 yalign 0.0 xalign 0.1 xzoom -1.0
        easein 0.5 zoom 2.5 yalign 0.05 xpos -0.2
    show expression Text("'Naomi?'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.85 yalign 0.8
    pause
    show expression Text("'You're awake!'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.85 yalign 0.8
    pause
    show expression Text("Where...am I?", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    show musician shy:
        zoom 2.5 yalign 0.05 xpos -0.2 xzoom -1.0
    show expression Text("'The hospital.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.85 yalign 0.8
    pause
    show musician troubled:
        zoom 2.5 yalign 0.05 xpos -0.2 xzoom -1.0
    show expression Text("'You've been out for two days.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("Two days...?", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    show expression Text("The cat...?", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    show musician shy:
        zoom 2.5 yalign 0.05 xpos -0.2 xzoom -1.0
    show expression Text("'It's safe. The vet brought you in.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    # Kirako's (kirako_cake). Nobody says who left it
    show expression Text("There's a plate by the bed, with a cloth over it.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("I heard someone playing.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    show musician shy2:
        zoom 2.5 yalign 0.05 xpos -0.2 xzoom -1.0
    show expression Text("'...I didn't know what else to do.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("It still stops in the same place.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show musician shy:
        zoom 2.5 yalign 0.05 xpos -0.2 xzoom -1.0
    show expression Text("'...It's not finished.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.85 yalign 0.8
    pause
    # Her answer: the ending she never told him
    show expression Text("Hm, hm-hm...", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.9 yalign 0.8
    pause
    hide text
    show musician surprised:
        zoom 2.5 yalign 0.05 xpos -0.2 xzoom -1.0
    pause
    show expression Text("'That's...the ending.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.85 yalign 0.8
    pause
    show expression Text("I should have told you sooner.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show musician happy:
        zoom 2.5 yalign 0.05 xpos -0.2 xzoom -1.0
    show expression Text("'Rest. I'll go get the doctor.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    show expression Text("'...Then hum it again for me.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.95 yalign 0.8
    pause
    scene black with Dissolve(2.0)

    # Final cutscene
    stop music fadeout 3
    show text "{color=#ffffff}Rows of empty chairs. The same few notes.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}Hm, hm-hm... That's all I've got, Hideo.{/color}" zorder 3:
        xalign 0.5 yalign 0.8
    with dissolve
    pause
    show text "{color=#ffffff}'Don't stop.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause
    show text "{color=#ffffff}'I want to hear the rest.'{/color}" zorder 3:
        xalign 0.7 yalign 0.3
    with dissolve
    pause

    # Backstage
    show text "{color=#ffffff}A few months later, he played it at a small live house.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    show text "{color=#ffffff}He saved me a spot. Not in the front row this time.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    # TODO: the finished song, once there is a recording (Yujiro's has dance.mp3 here)
    hide text
    # Picture 1: he looks at her from the stage, while she's behind the curtain.
    play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
    # A small zoom out, so they're both in view from the start
    show musician_cutscene_3a:
        xalign 0.95 yalign 0.0 zoom 1.25
        pause 3.0
        ease 6.0 zoom 1.0
    with Fade(2.0,0.5,0.5)
    pause
    show expression Text("All those people. And he was looking at me.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.5 yalign 0.93
    with dissolve
    pause
    hide text with dissolve
    # Picture 2: the almost-kiss behind the curtain
    play sound "<from 1 to 6>fangirl.mp3" fadeout 1.0
    show musician_cutscene_3b zorder 1:
        xalign 0.47 yalign 0.3 zoom 1.0
        pause 2.0
        ease 10.0 zoom 1.2
    with Dissolve(2.0)
    pause
    show expression Text("'They want one more.'", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.7 yalign 0.93
    with dissolve
    pause
    # She always asked him for more (the flashbacks)
    show expression Text("...So do I.", color="#ffffff", outlines=[(3, "#00000099", 0, 0)]) as text zorder 3:
        xalign 0.3 yalign 0.93
    with dissolve
    pause
    hide musician_cutscene_3a
    hide musician_cutscene_3b
    show black1 zorder 2:
        xalign 0.5 yalign 1.0 #full close
    show black2 zorder 2:
        xalign 0.5 yalign 0.0 #full close
    show text "{color=#ffffff}And this time, everyone listened.{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with Fade(2.0,0.5,0.5)
    pause
    hide text
    call notebook_ending("musician", awake=True)
    show text "{color=#ffffff}Thank you for playing!{/color}" zorder 3:
        xalign 0.5 yalign 0.5
    with Fade(2.0,0.5,0.5)
    pause
    $ renpy.full_restart()


label musician_ending:
    show musician shy2:
        xalign 0.5 zoom 1.0 yalign 0.5
        linear 0.5 xalign 0.9 zoom 1.0 yalign 0.5
    show kirako happy with moveinleft:
        xalign 0.2
    if story_flags.get("musician_cafe_show_day", totaldays) == totaldays:
        kirako "Well! I don't know what that was, but I liked it."
    else:
        kirako "Well! I don't know what that was last night, but I liked it."
    kirako "We should have you back."
    show musician shy2
    musician "...Maybe."
    kirako "And we'll still be in business."
    naomi happy "I'm so glad."
    # Repeat the position, or she jumps to the middle and covers him
    show kirako pout:
        zoom 1.0 xalign 0.2
    kirako "Your train isn't for an hour, Naomi dear."
    show kirako happy:
        zoom 1.0 xalign 0.2
    kirako "I'll pack you some cake."
    show kirako wink:
        zoom 1.0 xalign 0.2
    kirako "The night is still young, darlings!"
    hide kirako with moveoutleft
    show musician shy:
        xalign 0.9 zoom 1.0 yalign 0.5
        linear 0.5 xalign 0.5 zoom 1.0 yalign 0.5

    # Just the two of them. Under 6 points, so he almost asks her, and she
    # almost answers
    musician "You're leaving."
    naomi relieved "Tonight."
    show musician shy2
    musician "...That's a shame."
    naomi blush "Is it?"
    show musician shy
    musician "For the pudding."
    naomi smirk "For the pudding."
    # Also in last_day_goodbye_musician, which doesn't play if he's here tonight
    musician "There's a tea house in Ueno. They've asked me to play there."
    naomi surprised "The shamisen?"
    show musician shy2
    musician "...Every week. It only has nine chairs."
    naomi relieved "That's plenty."
    show musician happy
    musician "...Yeah. It is."
    naomi thinking "(He's tapping our song on the table. All the way to the end.)"
    show musician shy
    # His version of Yujiro's empty desk (merchant_ending_ordinary)
    musician "I told them to sell eight."
    naomi surprised "Is one of them broken?"
    show musician shy2
    musician "...No."
    naomi blush "(Oh.)"
    show musician shy
    musician "In case someone's late."
    naomi blush "Hideo, I..."
    show musician shy2
    musician "...It's far. I know."
    naomi troubled "(From home? I don't even know how far that is.)"
    window hide
    pause
    show musician shy
    musician "You won't forget the song?"
    naomi relieved "I'll hum it on the train."
    show musician happy
    musician "...Don't stop halfway."
    naomi relieved "I won't."
    hide musician with dissolve
    window hide
    pause
    naomi thinking "(Nine chairs. One of them's mine.)"
    naomi troubled "(Someone saved me a seat before.)"
    # In real life he saved her a seat, and the accident was the day before.
    # musician_ending_irl quotes this line
    $ day_display = False
    window hide
    scene black with Pixellate(2.0, 5)
    show text "{color=#ffffff}'I saved you a seat. For tomorrow.'{/color}":
        xalign 0.5 yalign 0.5
    with dissolve
    pause
    hide text with dissolve
    $ day_display = True
    scene bg caferight_empty
    show cafetableright zorder 3.0
    with Fade(0.5, 0.0, 1.0)
    naomi pain "(...Did I ever get there?)"
    call going_home("musician")

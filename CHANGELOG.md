# Changelog

The same notes as a page, which Day's Settings → What's New opens: <https://enrzh.github.io/Day/changelog/>. That page is built from `changelog/releases.json` with `python3 scripts/changelog.py`.

What changed in each version of Day, newest first. Day comes from the [App Store](https://apps.apple.com/app/day-calendar/id6822896434), which delivers updates itself, so there is no separate update feed; these are the notes from the store's "What's New", with what each version added on top of the one before.

## 2.5.0 · iPhone and iPad

- Three pages on iPhone, in a row under the bar: Calendar, Ask Day and Subscriptions. Tap a symbol, or draw your finger along the row. On iPad both new pages open from the sidebar and the view menu.
- Ask Day: ask what’s on today, what’s next or when you’re free tomorrow, or type something to add, like “Dentist Friday at 10 am”. Answers come from your calendar on this device.
- Your own AI: under Settings › AI & Siri, choose “Your own API key” for Claude, OpenAI, Gemini, Grok, Mistral, DeepSeek, OpenRouter or another service. Ask Day then answers free questions and follow-ups, and New Event uses the same engine. Off until you connect a key and allow sending.
- More models that run on your device, under Settings › AI & Siri: Qwen 3, Granite 4, SmolLM3 and Phi-4 mini. They need 8 or 12 GB of memory and read dates less reliably than Qwen 2.5.
- Subscriptions: turn on Subscription for a repeating event or reminder and give it an amount. The page shows the month with what’s still to pay, what will be charged and what’s paid, and every subscription per month and per year.
- A reminder can be a subscription you pay yourself, like rent: ticking it off marks it paid.
- New Event reads an amount: “Spotify 10.99 € monthly” becomes a monthly subscription.
- Each subscription gets a symbol Day picks from its name on your device. Tap it to choose another one or a photo.
- Income on the Subscriptions page: add what comes in, the same every month or different each time. For a changing amount Day asks you on the day, at a time you choose. The page then shows what’s left.
- Repeat fits on one page: what you picked stands in words at the top, with the next dates.
- With iCloud Sync on, amounts and symbols follow you to your other devices.
- Smoother all round: pages slide into place, a reminder’s details open out of its row, and lists move when you tick something off. With Reduce Motion on, they fade.
- With nothing coming up, the bar keeps a quiet line that opens the Up Next list, which then reaches on to your next event.
- iPhone Duo unfolded: the pages have a place of their own, as a row under the month or as a column in the strip at the side.
- Surfaces under Settings: “Solid” now goes for buttons and bars too, not only for sheets. “Liquid Glass” stays the default.
- Subscriptions remind you: before a renewal, and three days before the last day to cancel.
- New widget: Daily Budget shows about what you can spend a day, and your next payments.
- New Event and Ask Day also read income, like “Salary 2,500 €”. Where a line could be either, Day asks.
- Ask Day and Subscriptions can be switched off under Settings › Tabs. With both off, Day shows only the calendar.

Fixes:

- Repeating events: change, move or delete all of them at once, not only this one or those after it. Repeating reminders ask whether you mean this one or all upcoming ones.
- Subscriptions: “Change Date…” moves the day you’re charged, and a moved date no longer lists the subscription twice.
- A repeat on the 31st comes once a month, on the last day where a month is shorter.
- A repeating reminder ticked off late comes back for today when today is one of its days, not for tomorrow.
- Bulk Reminders opened from a new reminder start on that reminder’s day and time.
- Texts that still appeared in English in other languages are translated.
- Birthdays from Google can be moved to another date, and Day no longer shows you as invited to them.
- Renaming a reminder list or a group keeps the new name.
- On days when the clocks change, events land where you drop them.
- Day reads better at large text sizes and with VoiceOver.
- Smaller fixes and a tidier inside.

## 2.5.0 · Mac

- Two new pages: Ask Day and Subscriptions. Open them from the sidebar, the view menu or the Calendar menu.
- Ask Day: ask what’s on today, what’s next or when you’re free tomorrow, or type something to add, like “Dentist Friday at 10 am”. Answers come from your calendar on this Mac.
- Your own AI: under Settings › AI & Siri, choose “Your own API key” for Claude, OpenAI, Gemini, Grok, Mistral, DeepSeek, OpenRouter or another service. Ask Day then answers free questions and follow-ups, and New Event uses the same engine. Off until you connect a key and allow sending.
- More models that run on your device, under Settings › AI & Siri: Qwen 3, Granite 4, SmolLM3 and Phi-4 mini. They need 8 or 12 GB of memory and read dates less reliably than Qwen 2.5.
- Subscriptions: turn on Subscription for a repeating event or reminder and give it an amount. The page shows the month with what’s still to pay, what will be charged and what’s paid, and every subscription per month and per year.
- A reminder can be a subscription you pay yourself, like rent: ticking it off marks it paid.
- New Event reads an amount: “Spotify 10.99 € monthly” becomes a monthly subscription.
- Each subscription gets a symbol Day picks from its name on your Mac. Click it to choose another one or a photo.
- Income on the Subscriptions page: add what comes in, the same every month or different each time. For a changing amount Day asks you on the day, at a time you choose. The page then shows what’s left.
- Repeat fits on one page: what you picked stands in words at the top, with the next dates.
- With iCloud Sync on, amounts and symbols follow you to your other devices.
- Menu bar, all new: click the item for your next event with Join and Directions, and the days ahead. The icon shows today’s date.
- Event cards: a meeting counts down at the top right with Join at hand, and birthdays get a card of their own. Choose when, and whether with a sound, under Settings › Menu Bar.
- With “Keep After Quitting Day” on, the cards announce every event in place of Day’s notifications. “Running Late” opens a mail to the guests.
- Surfaces under Settings: “Solid” now goes for buttons and bars too, not only for sheets. “Liquid Glass” stays the default.
- Subscriptions remind you: before a renewal, and three days before the last day to cancel.
- New widget: Daily Budget shows about what you can spend a day, and your next payments.
- New Event and Ask Day also read income, like “Salary 2,500 €”. Where a line could be either, Day asks.
- Ask Day and Subscriptions can be switched off under Settings › Pages. With both off, Day shows only the calendar.

Fixes:

- Repeating events: change, move or delete all of them at once, not only this one or those after it. Repeating reminders ask whether you mean this one or all upcoming ones.
- Subscriptions: “Change Date…” moves the day you’re charged, and a moved date no longer lists the subscription twice.
- A repeat on the 31st comes once a month, on the last day where a month is shorter.
- A repeating reminder ticked off late comes back for today when today is one of its days, not for tomorrow.
- Bulk Reminders opened from a new reminder start on that reminder’s day and time.
- The symbols in Settings keep clear of the text, and in Editorial the title bar has the page’s color.
- Texts that still appeared in English in other languages are translated.
- Birthdays from Google can be moved to another date, and Day no longer shows you as invited to them.
- Renaming a reminder list or a group keeps the new name.
- On days when the clocks change, events land where you drop them.
- Day reads better at large text sizes and with VoiceOver.
- Reminders, Up Next and Favorites take clicks on the whole row, not only on the text.
- Smaller fixes and a tidier inside.

## 2.4.0 · iPhone and iPad

- Free for 3 days: everything in Day works for 3 days from when you start them. To keep it after that, Day Lifetime is one purchase, with Family Sharing and no subscription. Without it your calendar and reminders stay readable.
- Bought Day before? It stays yours, with everything in it, at no extra cost.
- Rewind, in Settings under Looking Back: the last twelve months, each day ringed in the colours of its calendars and lists. Tap a day for its events, their photos and the reminders you ticked off.
- A second look for Day: Editorial. Choose it in Settings › Appearance › Design, and switch back to Classic any time.
- Editorial sets Day on warm paper, with serif month names, dates and times, small spaced labels and fine hairlines instead of filled boxes.
- The month on iPhone: the selected day's list under a "Today" heading with a summary, events on a timeline, and what's on now as a card with a progress bar and the minutes left.
- Day, three days and week: serif hours, hairline grid lines and the running event highlighted. Week Overview and Year follow with cards on hairlines and today as a thin ring.
- iPad and Mac: today's list in the sidebar under the small month, and a view switch whose highlight slides between views.
- Event and reminder cards, Up Next, search, Week in Review, Settings, Reminders, the editor and Quick Add all take the new look.
- Widgets and the Apple Watch follow the design you choose, automatically.
- New widgets: Clock puts the next hours on a clock face, Digital Clock shows the time in large numerals with what's on or next.
- Quick Add, Siri and the Watch understand more repeats: several weekdays, working days, every other week, the first or last weekday of a month, and an end date.

Fixes:

- Settings › Widgets shows the large widgets whole again.
- Smaller fixes and a tidier inside.

## 2.4.0 · Mac

- Free for 3 days: everything in Day works for 3 days from when you start them. To keep it after that, Day Lifetime is one purchase, with Family Sharing and no subscription. Without it your calendar and reminders stay readable.
- Bought Day before? It stays yours, with everything in it, at no extra cost.
- Rewind, in Settings under Looking Back: the last twelve months, each day ringed in the colours of its calendars and lists. Tap a day for its events, their photos and the reminders you ticked off.
- A second look for Day: Editorial. Choose it in Settings › Appearance › Design, and switch back to Classic any time.
- Editorial sets Day on warm paper, with serif month names, dates and times, small spaced labels and fine hairlines instead of filled boxes.
- Day, three days and week: serif hours, hairline grid lines and the running event highlighted. Week Overview and Year follow with cards on hairlines and today as a thin ring.
- iPad and Mac: today's list in the sidebar under the small month, and a view switch whose highlight slides between views.
- Event and reminder cards, Up Next, search, Week in Review, Settings, Reminders, the editor and Quick Add all take the new look.
- Widgets follow the design you choose, automatically.
- New widgets: Clock puts the next hours on a clock face, Digital Clock shows the time in large numerals with what's on or next.
- Quick Add and Siri understand more repeats: several weekdays, working days, every other week, the first or last weekday of a month, and an end date.

Fixes:

- Settings › Widgets shows the large widgets whole again.
- Smaller fixes and a tidier inside.

## 2.3.4 · iPhone and iPad

- Habits done several times a day: set Per Day (2× to 12×) on a repeating reminder’s card. Tap the circle in the list to count one; the card shows a ring with Count One, Take One Back and Skip, and the last one ticks the reminder off.
- Remind Every (1 to 4 hours) nudges you after the habit’s time until 9 pm while the day isn’t done, says how far you’ve come, and lets you count one right from the notification.
- With iCloud Sync on, habit counts and settings follow you to your other devices. Counting on your iPhone and Mac at the same time adds up.
- A habit’s settings are grouped as in Settings: Rules, Goal (with this week as dots) and Values.
- Siri works without Apple’s Reminders and Calendar apps (iOS 27): “Remind me …” and “Add to my calendar” go straight into Day’s default list and calendar.
- Siri understands a whole sentence: “Remind me tomorrow at 1 pm to go to school” becomes “Go to school” at 1 pm. Add Reminder and Add Event ask the way Apple’s apps do and answer with a small card. Siri also knows Day as “Day Calendar”.
- Siri Code Word (Settings › AI & Siri): pick a word of your own in your language and add it to Shortcuts. Say it, then the sentence, and Day tells a reminder from an event by itself.
- Convert in the ⋯ menu: a reminder becomes an event and an event a reminder, with title, notes, link, time, repeat, alerts, place, star and photo. Day first tells you what the other kind can’t hold, and most of it comes back when you convert back. Undo works too.
- On iPhone, Month folds to the selected week: drag the grabber, the month or the week up and the day’s list gets the screen; drag down for the whole month. The month follows your finger, and (i) unfolds it to show event names.
- Up Next counts down: in the last quarter hour before an event its colour bar fills, and while the event is on the bar empties as it passes. Events that are on show the same in the day’s lists.
- Tapping something in the Up Next list opens its card right there, growing out of its row, and closing it takes you back to the list.
- Pinching between Month, Week Overview and Year follows your fingers and springs back if you don’t go far; spreading a month on the year page opens it. An event card from Week Overview grows out of its row, and an event dragged on the timeline glides from one quarter hour to the next, its time counting along.
- On-Device AI and the Siri Code Word are now one page in Settings: AI & Siri.
- Swipes keep your finger’s speed: the week strip and the day’s list glide on from where you let go, and the next day comes in under your finger as you swipe the list.

Fixes:

- A habit done several times a day isn’t marked Overdue after its time (the card says “2 of 8 Today”), and its If Not Done rule waits until the day is over.
- The card’s buttons fit on one line; Skip becomes its symbol when space is short.
- A one-off reminder’s card no longer opens with a Reminder heading. Habits keep theirs.
- A finger lifting at the end of a pinch no longer selects a day or a month.
- Smaller fixes and a tidier inside.

## 2.3.4 · Mac

- Habits done several times a day: set Per Day (2× to 12×) on a repeating reminder’s card. Click the circle in the list to count one; the card shows a ring with Count One, Take One Back and Skip, and the last one ticks the reminder off.
- Remind Every (1 to 4 hours) nudges you after the habit’s time until 9 pm while the day isn’t done, says how far you’ve come, and lets you count one right from the notification.
- With iCloud Sync on, habit counts and settings follow you to your other devices. Counting on your Mac and iPhone at the same time adds up.
- A habit’s settings are grouped as in Settings: Rules, Goal (with this week as dots) and Values.
- Siri works without Apple’s Reminders and Calendar apps (macOS 27): “Remind me …” and “Add to my calendar” go straight into Day’s default list and calendar.
- Siri understands a whole sentence: “Remind me tomorrow at 1 pm to go to school” becomes “Go to school” at 1 pm. Add Reminder and Add Event ask the way Apple’s apps do and answer with a small card. Siri also knows Day as “Day Calendar”.
- Siri Code Word (Settings › AI & Siri): pick a word of your own in your language and add it to Shortcuts. Say it, then the sentence, and Day tells a reminder from an event by itself.
- Convert in the ⋯ menu: a reminder becomes an event and an event a reminder, with title, notes, link, time, repeat, alerts, place, star and photo. Day first tells you what the other kind can’t hold, and most of it comes back when you convert back. Undo works too.
- Up Next counts down: in the last quarter hour before an event its colour bar fills, and while the event is on the bar empties as it passes. Events that are on show the same in the day’s lists.
- Pinching on the trackpad between Month, Week Overview and Year follows your fingers and springs back if you don’t go far. An event card from Week Overview grows out of its row, an event dragged on the timeline glides from one quarter hour to the next, and cards, menus and hover settle smoothly from where they are.
- On-Device AI and the Siri Code Word are now one page in Settings: AI & Siri.
- Swiping the week strip with the trackpad keeps your fingers’ speed and glides on from where you let go.

Fixes:

- A habit done several times a day isn’t marked Overdue after its time (the card says “2 of 8 Today”), and its If Not Done rule waits until the day is over.
- The card’s buttons fit on one line; Skip becomes its symbol when space is short.
- A one-off reminder’s card no longer opens with a Reminder heading. Habits keep theirs.
- A finger lifting at the end of a pinch no longer selects a day or a month.
- Smaller fixes and a tidier inside.

## 2.3.3 · iPhone and iPad

- A habit’s card now shows its streak at a glance: a flame with the current run in days, weeks or months, and your latest days as a chain – done, missed, forgiven, and today if it’s still due.
- Under the streak: how often it’s done, your best run, the weeks a weekly goal was met, and for a habit you track a number, its latest value (tap to log a new one). “Record!” shows when your current run is your best.
- Milestones under the chain light up as your best run reaches them.
- Mark as Completed fills today’s link in the chain before the card closes, so you see the streak grow.
- A habit’s settings now fold away under Adjust Habit, and a free pass is part of the goal: choose “With a Free Pass a Week” instead of a separate switch.

Fixes:

- A habit with a free pass a week could show a best run that was too short. It now counts the longest stretch with at most one missed day in each week.
- New Event: switching between Event and Reminder keeps what you typed and the day and time. A time you picked in the timeline or in Free Time stays when you make it a reminder instead, in Quick Add and in the full form.
- Smaller fixes and a tidier inside.

## 2.3.3 · Mac

- A habit’s card now shows its streak at a glance: a flame with the current run in days, weeks or months, and your latest days as a chain – done, missed, forgiven, and today if it’s still due.
- Under the streak: how often it’s done, your best run, the weeks a weekly goal was met, and for a habit you track a number, its latest value (tap to log a new one). “Record!” shows when your current run is your best.
- Milestones under the chain light up as your best run reaches them.
- Mark as Completed fills today’s link in the chain before the card closes, so you see the streak grow.
- A habit’s settings now fold away under Adjust Habit, and a free pass is part of the goal: choose “With a Free Pass a Week” instead of a separate switch.

Fixes:

- A habit with a free pass a week could show a best run that was too short. It now counts the longest stretch with at most one missed day in each week.
- New Event: switching between Event and Reminder keeps what you typed and the day and time. A time you picked in the timeline or in Free Time stays when you make it a reminder instead, in Quick Add and in the full form.
- Smaller fixes and a tidier inside.

## 2.3.2 · iPhone and iPad

- Settings › Reminders › Late Repeats Move Along: a repeating reminder you tick off days late comes again counted from the day you did it, also when it repeats on several days.
- A repeating reminder that is days late offers “Done, Repeat from Today” on its card, to move the series on just this once.
- A reminder’s card: If Not Done › When marks it done or skips it right after its time, instead of the next day.
- Settings › Event Alerts › Also for Events with Their Own Alert: Day notifies for an event even when its own alert is at the same time (on by default on the Mac). An event’s card says when Calendar notifies instead.

Fixes:

- An Urgent reminder’s alarm stays set: Day no longer drops an alarm that is already right when it looks at your reminders again in the background, and the reminder’s details say when no alarm is set yet.
- Apple Watch complications update right away when you change Day’s settings on iPhone.
- Reminder cards, a list’s day and Quick Add follow Settings › Sheets (Liquid Glass or Solid).
- An event’s card shows an alert the invitation brings twice only once.
- On Liquid Glass, a reminder’s card is see-through like an event’s.
- Undo after ticking off a late repeating reminder also puts its series back where it was.
- If Not Done › Right After Its Time says that while Day is closed, it happens the next time iOS lets Day run.
- Holiday and subscribed calendars are downloaded without cookies or stored credentials.
- iPad: the buttons in the top bar are all the same height.
- Smaller fixes and a tidier inside.

## 2.3.2 · Mac

- Settings › Reminders › Late Repeats Move Along: a repeating reminder you tick off days late comes again counted from the day you did it, also when it repeats on several days.
- A repeating reminder that is days late offers “Done, Repeat from Today” on its card, to move the series on just this once.
- A reminder’s card: If Not Done › When marks it done or skips it right after its time, instead of the next day.
- Settings › Event Alerts › Also for Events with Their Own Alert: Day notifies for an event even when its own alert is at the same time (on by default on the Mac). An event’s card says when Calendar notifies instead.
- Day for Mac now runs on Macs with Apple silicon only, and the download is about half the size.

Fixes:

- Calendar › Refresh (⌘R) shows “Refreshing” at the top of the calendar while your accounts are asked for what’s new.
- Reminder cards, a list’s day and Quick Add follow Settings › Sheets (Liquid Glass or Solid).
- The card that opens beside an event or reminder is no longer cut off at the sides.
- Event notifications are no longer set up again each time Day refreshes.
- The Settings window opens where and as big as you last left it.
- An event’s card shows an alert the invitation brings twice only once.
- Settings says when macOS doesn’t start Day in the background, and a second window opens beside the first instead of on top of it.
- Today, New Event and search always stay in the top bar, also in languages with longer words, instead of slipping into the » menu.
- On Liquid Glass, a reminder’s card is see-through like an event’s.
- Undo after ticking off a late repeating reminder also puts its series back where it was.
- Holiday and subscribed calendars are downloaded without cookies or stored credentials.
- Smaller fixes and a tidier inside.

## 2.3.1 · iPhone and iPad

- New view: Week Overview. A card for each day and one for reminders without a date, the whole week at a glance. Drag an item onto another day to move it.
- New widgets: This Week, with arrows to page through the weeks, and a large Month that shows event titles in its days.
- Settings › Calendar › Views: choose which views Day offers.
- iPad: a new sidebar. Favorites and Reminders are tiles with their counts, the month marks busy days with dots in your calendars’ colors, and accounts fold away (a folded one says how many of its calendars are shown).
- iPad: a calmer top bar. Up Next, Favorites and Reminders move to the bottom, and search is a magnifying glass.
- iPad: the sidebar’s month grows with your text size, and a keyboard’s arrow keys move the day.
- Touch and hold a calendar in the sidebar to show only that one, or all of them again.
- A reminder whose time has passed today counts as overdue and comes first, before ones left from earlier days: in the widgets, on the Lock Screen, on Apple Watch and in Siri.
- Widgets pick up changes made in Calendar, Reminders or on another device sooner.

Fixes:

- A reminder you add with + in a list gets the time the day’s other reminders share.
- Siri: today’s reminders follow Day’s Reminders setting and the lists you hide, and the next event and today’s plan include subscribed calendars.
- Siri on Apple Watch leaves out the calendars you hide on iPhone.
- Ticking off a reminder is quicker.
- All-day times are labeled the same everywhere.
- A short event in Day or Week view is easier to tap when the hours are zoomed small.
- Refresh is no longer in the View menu: pull down to refresh.

## 2.3.1 · Mac

- New view: Week Overview. A card for each day and one for reminders without a date, the whole week at a glance. Drag an item onto another day to move it.
- New widgets: This Week, with arrows to page through the weeks, and a large Month that shows event titles in its days.
- Settings › Calendar › Views: choose which views Day offers.
- A new sidebar. Favorites and Reminders are tiles with their counts, the month marks busy days with dots in your calendars’ colors, and accounts fold away (a folded one says how many of its calendars are shown). Tiles and days respond to the pointer.
- A calmer top bar: search is a magnifying glass, and Favorites and Reminders are in the sidebar.
- The menu bar item that stays after you quit Day now shows holidays and subscribed calendars too.
- Right-click a calendar in the sidebar to show only that one, or all of them again.
- A reminder whose time has passed today counts as overdue and comes first, before ones left from earlier days: in the widgets and in Siri.
- Widgets pick up changes made in Calendar, Reminders or on another device sooner.

Fixes:

- A reminder you add with + in a list gets the time the day’s other reminders share.
- Siri: today’s reminders follow Day’s Reminders setting and the lists you hide, and the next event and today’s plan include subscribed calendars.
- Ticking off a reminder is quicker.
- All-day times are labeled the same everywhere.
- A short event in Day or Week view is easier to click when the hours are zoomed small.
- Refresh is no longer in the View menu: press ⌘R.

## 2.3.0 · iPhone and iPad

- New: Bulk Reminders. Type one reminder per line and Day makes a temporary list, shown as one element in the calendar and removed once everything is ticked off. Find it in New Reminder and in Quick Add.
- Changes from another device show up sooner: coming back to Day asks your accounts to sync and reads changes again.
- A setting you put back to its default now stays that way on your other devices too.
- Photos waiting for iCloud are sent again automatically after a connection problem.
- The Up Next widget shows an overdue reminder as its big card when nothing else is coming up.
- Day view: more than three all-day items and overdue reminders become one row that opens the full list.
- iPad: pop-up windows use more of the screen.

Fixes:

- Deleting or moving one date of a repeating event that has changed elsewhere no longer hits another date or the whole series.
- A repeating reminder’s next date is no longer ticked off by accident, by an out-of-date widget or Apple Watch face or by an end-of-day rule.
- A snoozed notification no longer arrives once the item was ticked off or deleted in Day.
- A snoozed urgent alarm stops ringing once you tick the reminder off in Day.
- Day asks once for permission to send notifications if you were never asked, so your alerts arrive.
- “Mark as Done” on an old notification no longer ticks off the next date of a repeating reminder.
- An already scheduled leave-by alert stays when the route can’t be worked out again, for example without a connection.
- Reminders captured on the Apple Watch are kept until your iPhone can save them.
- Up Next: ticked-off items leave the list at once, even when only one is left.
- Photos you change during an iCloud sync are no longer lost.
- Month: the list of events does less work while it is open.
- A time-to-leave alert rings at once if it is already time, and only once.

## 2.3.0 · Mac

- New: Bulk Reminders. Type one reminder per line and Day makes a temporary list, shown as one element in the calendar and removed once everything is ticked off. Find it in New Reminder and in Quick Add.
- Changes from another device show up sooner: coming back to Day asks your accounts to sync and reads changes again. On the Mac it also happens every five minutes.
- A setting you put back to its default now stays that way on your other devices too.
- Photos waiting for iCloud are sent again automatically after a connection problem.
- The Up Next widget shows an overdue reminder as its big card when nothing else is coming up.
- Day view: more than three all-day items and overdue reminders become one row that opens the full list.
- Mac: pop-up windows open larger.
- Time-sensitive notifications are supported, and Settings shows how alerts stay visible until you close them.
- Reminders appear as soon as you return to Day after allowing access in System Settings, without a restart.

Fixes:

- Deleting or moving one date of a repeating event that has changed elsewhere no longer hits another date or the whole series.
- A repeating reminder’s next date is no longer ticked off by accident, by an out-of-date widget or by an end-of-day rule.
- A snoozed notification no longer arrives once the item was ticked off or deleted in Day.
- Day asks once for permission to send notifications if you were never asked, so your alerts arrive.
- “Mark as Done” on an old notification no longer ticks off the next date of a repeating reminder.
- An already scheduled leave-by alert stays when the route can’t be worked out again, for example without a connection.
- Up Next: ticked-off items leave the list at once, even when only one is left.
- Photos you change during an iCloud sync are no longer lost.
- Month: the list of events does less work while it is open.
- Switching back to Day brings alerts, subscribed calendars, holidays and reminder rules up to date.

## 2.2.8 · iPhone and iPad

- Day is much smaller to download and takes less space.
- Day does less work when it starts and when you come back to it.

Fixes:

- Notifications show Day’s logo instead of an old date while the date icon is on.
- Apple Watch: calendars and lists you hide on the iPhone are now left out on the watch too, in the app and on watch faces.
- Apple Watch: today’s date sits in the Today heading instead of floating beside the clock.
- Notifications for events you deleted or moved while Day wasn’t running are taken away.
- Apple Watch: an overdue reminder’s line is red.
- Sort and display options in lists, and the color names in widgets and on the watch, are translated.

## 2.2.8 · Mac

- Menu bar: it names your next appointment instead of an old overdue reminder, and stays current while Day’s window is closed.
- Unfinished stays in sight: reminders you haven’t ticked off come along to today, in Month, Week, 3 Days, Day and the widgets.
- Religious holidays: show the Christian, Orthodox, Jewish, Islamic, Hindu or Buddhist holidays.
- Chinese almanac: the lunar date and what each day is good for, translated on your device if you like.
- Holiday calendars: add the public holidays of a country or region under Settings › Calendars. They show in the calendar, Up Next and the widgets.
- School holidays too, for many European countries and a few others (data: OpenHolidaysAPI.org).
- Calendar subscriptions: add any webcal or https calendar link under Settings › Calendars. Its events show read-only, also in the widgets.
- Reminders that already have an alert in Apple’s Reminders: Day can notify too. Switch it on for all in Settings, or for one on its card.
- Menu bar: “Keep After Quitting Day” leaves the item there after you quit Day and brings it back at login.
- Photos reach your other devices within seconds, through iCloud itself: iCloud Drive no longer has to be on.
- The Up Next list shows the current time as a line between today's events.
- Menu bar: the next event or reminder shows as a card with its time, place and calendar, and a Join or Directions button.
- Holiday names show under the dates in Month, and an optional Chinese Almanac card shows the lunar date.
- Up Next: overdue reminders come first.

Fixes:

- Day takes less space and does less work when it starts and when you come back to it.
- Menu bar: Join and Directions open again.
- More Calendars: holidays, subscriptions and religious calendars are now in one place under Settings › Calendars.
- Long names no longer hide what happened in the Undo bubble.
- The Quick Add engine is now called Calendar Engine.
- Menu bar: your accounts are synced every few minutes while the item shows.
- Quick Add and dictation read more ways of saying a time, such as “at ten”.
- Day asks your accounts to sync when it starts, so changes made elsewhere show sooner.
- Undo in the bottom bar is now an icon.
- Menu bar: an event that has begun reads “until …” again instead of “in 1 min”.
- Menu bar: the item opens its menu over apps in full screen too.
- Alerts: when Day updates its alerts, the ones it keeps are replaced in place, so none go missing if Day is closed halfway.
- Run in Background for Notifications: Day starts again by itself if it quits unexpectedly, so alerts keep coming.
- Day asks for an App Store rating once you’ve used it for a while: after three new events on four different days, at most once a version and months apart.

## 2.2.7 · iPhone and iPad

- Unfinished stays in sight: reminders you haven’t ticked off come along to today, in Month, Week, 3 Days and Day, in the widgets and on your Apple Watch.
- Religious holidays: show the Christian, Orthodox, Jewish, Islamic, Hindu or Buddhist holidays.
- Holiday names right under the date in Month.
- Chinese almanac: the lunar date and what each day is good for, translated on your device if you like.

Fixes:

- More Calendars: holidays, subscriptions and religious calendars are now in one place under Settings › Calendars.
- Long names no longer hide what happened in the Undo bubble.
- The Quick Add engine is now called Calendar Engine.

## 2.2.6 · iPhone and iPad

- Holiday calendars: add the public holidays of a country or region under Settings › Calendars. They show in the calendar, Up Next and the widgets.
- School holidays too, for many European countries and a few others (data: OpenHolidaysAPI.org).
- Calendar subscriptions: add any webcal or https calendar link under Settings › Calendars. Its events show read-only, also in the widgets.
- Reminders that already have an alert in Apple’s Reminders: Day can notify too. Switch it on for all in Settings, or for one on its card.
- Up Next: overdue reminders come first and say since when.

Fixes:

- The day and week timeline no longer ends halfway up the screen: midnight rests just above the bottom bar.
- Quick Add and dictation read more ways of saying a time, such as “at ten”.
- Day asks your accounts to sync when it starts, so changes made elsewhere show sooner.
- Undo in the bottom bar is now an icon.
- Quick Add no longer turns a date without a time into 0:00.

## 2.2.5 · iPhone and iPad

- Photos reach your other devices within seconds, through iCloud itself: iCloud Drive no longer has to be on.
- The Up Next list shows the current time as a line between today's events.

Fixes:

- Alerts: when Day updates its alerts, the ones it keeps are replaced in place, so none go missing if Day is closed halfway.
- Day asks for an App Store rating once you’ve used it for a while: after three new events on four different days, at most once a version and months apart.

## 2.2.4 · iPhone and iPad

- Photos on events and reminders: add one on the card or in the editor. It syncs through iCloud to your other devices and shows behind the Days Counter widget.
- Templates have their own page in Settings, where you add, edit and delete them.
- Settings are tidier: Looking Back (Week in Review, Reminder Summary) comes first, then Manage, with much less text.
- Apple Watch: say or type a line to add an event or reminder, check the day and time, tap the tick; your iPhone saves it.
- Four new complications on the watch: Days Counter, the next reminder (tick it off right there), the date and the day's progress.
- Up Next as a Live Activity in the watch's Smart Stack.
- The watch app is simpler: each row shows only the title and time.

Fixes:

- Day view: jumping several days no longer makes the timeline shake.
- Week in Review: calendar names no longer hide under their bars, and the whole Reminder Summary row responds to a tap.
- iPhone Duo unfolded upright: the next-event and search bar sits evenly between the buttons.
- iPhone Duo folded: sheets reach the edge of the screen, the invitations button sits top right, and the view menu answers taps again.

## 2.2.4 · Mac

- Photos on events and reminders: add one on the card or in the editor. It syncs through iCloud to your other devices and shows behind the Days Counter widget.
- Templates have their own page in Settings, where you add, edit and delete them.
- Settings are tidier: Looking Back (Week in Review, Reminder Summary) comes first, then Manage, with much less text.

Fixes:

- Day view: jumping several days no longer makes the timeline shake.
- Week in Review: calendar names no longer hide under their bars, and the whole Reminder Summary row responds to a tap.

## 2.2.3 · iPhone and iPad

- Widgets in Settings: every Day widget, drawn live with your own events in its real sizes, with how to add it to the Home Screen, Lock Screen or Control Center.
- Week in Review: your scheduled time against the week before, hours per calendar, the busiest day, free time and reminders done, for any of the last twelve weeks.
- Share a day or a week as a picture or as text, or only the times you're free; titles can be hidden.
- Templates: save a kind of event or reminder once (length, calendar, alerts, place, repeat) and start a new one from it in Quick Add, the editor or Shortcuts.
- Defaults for new events and reminders in Settings: length, alerts (as many as you like, at any time), a reminder's time and priority.
- Touch Response in Settings: Fast, Normal or Slow, for how quickly touch and hold and dragging react.
- Settings are sorted anew: Appearance, Up Next, Input, Default Apps, General and About; the Calendars and Reminders pages go from what's shown to new items to alerts.
- Favorites: star an event or reminder on its card. The yellow star next to Reminders opens them all, synced through iCloud.
- Days Counter widget: the days to an event or reminder, or since it. Pick from all or only favorites, choose a style (Classic, Bold, Calendar Page, Minimal) and a text color; also on the Lock Screen.
- Day Counter on Cards: an option in Settings that shows the days left at the top right of an event or reminder card.
- Look Ahead in Settings › Up Next: how far ahead an event comes first: the rest of today, the next event, 6, 12 or 24 hours, or a number of your own.
- Up Next shows a reminder's day and time like an event's.
- The large Up Next widget is tidier: aligned rows, a list that fills the space and a clear empty state.
- Reminders with a date but no time can have an alert or be urgent; they go off at 9:00.
- A new app icon, and new date icons for every day of the month.
- The Habits widget is gone.

Fixes:

- Ticking off a reminder that has only a date, before its day, now asks first.
- Saving or deleting no longer reloads the whole calendar.
- Spotlight and notifications are prepared in the background, so Day stays responsive.
- Up Next redraws only when the next item changes, which saves battery.
- Months, weeks and the year redraw less when you swipe.

## 2.2.3 · Mac

- Day in the menu bar: the next event and the rest of today, and a shortcut (⌃⌥N) that opens Quick Add from any app. Turn them on in Settings › General › Menu Bar.
- Widgets in Settings: every Day widget, drawn live with your own events in its real sizes, with how to add it to the desktop or Notification Center.
- Week in Review: your scheduled time against the week before, hours per calendar, the busiest day, free time and reminders done, for any of the last twelve weeks.
- Share a day or a week as a picture or as text, or only the times you're free; titles can be hidden (⌘⇧S).
- Templates: save a kind of event or reminder once (length, calendar, alerts, place, repeat) and start a new one from it in Quick Add, the editor or Shortcuts. On the Mac also from a day's right-click menu.
- Defaults for new events and reminders in Settings: length, alerts (as many as you like, at any time), a reminder's time and priority.
- Settings are sorted anew: Appearance, Up Next, Input, Default Apps, General and About; the Calendars and Reminders pages go from what's shown to new items to alerts.
- Resizing the window is smooth: the calendar follows while you drag and no longer falls behind.
- Switching months is much faster, with a new month calendar in the sidebar.
- A tidier top bar: ‹ Today › and New Event with search sit in two capsules, and the bar no longer overflows. The sidebar follows the window's width.
- Dictate in any language: Day now understands speech on this device with an optional Qwen model, detects the language by itself and no longer drops words after a pause.
- Reminder lists in the calendar: show a whole list as one element a day, with its progress.
- Reminder lists are sorted by day: Overdue, Today, Tomorrow, then each date; reminders without a date come last.
- Rename reminder lists, and add a list right from the editor.
- New look for the Reminder Summary and the reminder card.
- Favorites: star an event or reminder on its card. The yellow star next to Reminders opens them all, synced through iCloud.
- Days Counter widget: the days to an event or reminder, or since it, in four styles (Classic, Bold, Calendar Page, Minimal) and a text color of your choice.
- Day Counter on Cards: an option in Settings that shows the days left at the top right of an event or reminder card.
- Look Ahead in Settings › Up Next: how far ahead an event comes first: the rest of today, the next event, 6, 12 or 24 hours, or a number of your own.
- Reminders with a date but no time can have an alert or be urgent; they go off at 9:00.
- On-Device AI in Settings: choose the engines for Quick Add and dictation and manage the models.
- Keyboard Shortcuts in Settings: see every shortcut and change it.
- A new welcome tour and a new app icon.
- What's New now opens inside the app.
- The Habits widget is gone.
- A Mac with a touchscreen answers fingers like an iPad, with Touch Response.
- Quick Add understands spoken Chinese and lines that mix languages.

Fixes:

- Ticking off a reminder that has only a date, before its day, now asks first.
- A renamed or recolored calendar shows its new name and color in the sidebar at once.
- Saving or deleting no longer reloads the whole calendar.
- Spotlight and notifications are prepared in the background, so Day stays responsive.
- The now line in the month no longer sits under the habits.
- List order and the habit graph sync through iCloud.
- The card is as tall as its content.
- The welcome pages use the window’s height.
- The Up Next bubble says “Today · all-day” for an all-day event.

## 2.2.2 · iPhone and iPad

- Dictate in any language: Day now understands speech on this device with an optional Qwen model, detects the language by itself and no longer drops words after a pause.
- Reminder lists in the calendar: show a whole list as one element a day, with its progress; tap it to tick items off. Widgets and Apple Watch follow.
- Search opens as a sheet with your recent searches.
- The next event and search share one capsule at the bottom; New Event sits on the right.
- New look for the Reminder Summary and the reminder card.
- On-Device AI in Settings: choose the engines for Quick Add and dictation and manage the models.
- A new welcome tour, and on iPad a page to see and change keyboard shortcuts.
- Rename reminder lists, and add a list right from the editor.
- Reminder lists are sorted by day: Overdue, Today, Tomorrow, then each date; reminders without a date come last.
- What's New now opens inside the app.
- Quick Add understands spoken Chinese and lines that mix languages.

Fixes:

- No more freeze with the keyboard up.
- The month's day list scrolls fully.
- Today and Reminders stay put when a sheet opens.
- The now line in the month no longer sits under the habits.
- List order and the habit graph sync through iCloud.
- The Up Next bubble says “Today · all-day” for an all-day event.
- iPad: ‹ Today › and New Event with search sit in two capsules in the top bar.

## 2.2.1 · iPhone and iPad

- iPhone Duo: Day uses the whole unfolded screen. Up Next and New Event sit at the bottom, and the month shows the day's events in a column on the right.
- iPhone Duo with the system strip beside it: Day's buttons move into the strip (search, views, New Event, Today, Reminders and the month's (i)). The strip follows light and dark mode, and the next event spans the area beside it.
- One fixed bottom bar on iPhone and in small iPad windows: views, the next event and search, with New Event at the bottom right next to search. The options to move the bar's buttons are gone.
- Search opens from its button into a field above the keyboard, with a round button to close it. On iPad, search sits in the top bar.
- iPad: the view switcher sits right after the title, Reminders has its own button in the top bar, and the header no longer has a Settings button.
- Reminder Summary: an activity graph of the last weeks, the share done on time as a ring, a chart by list and a short note about your week.
- What's New follows the app's language, and a language picked there is kept.
- Up Next widget: a reminder with a time that comes first shows as the big card, like an event.

Fixes:

- Folding, unfolding and turning the Duo: sheets and search close cleanly, the window gets its full frame back, and the bottom bar no longer goes missing after many changes.
- iPad: in a small window turned sideways, Day no longer resizes itself to full screen, and the title keeps clear of the window controls.
- Smoother: swiping between days and months redraws less, and event menus are built only when you open them.
- Settings opened from the menu keeps its sheet, so swiping it down no longer cuts the animation short.

## 2.2.1 · Mac

- The next event is a bubble at the bottom of the window, with the Reminders button beside it. Both are sized to the window.
- Zoom the whole window with ⌘+, ⌘- and ⌘0, from 80 % to 150 %.
- A Done button in a reminder list's bar closes the Reminders sheet.
- A new Reminder Summary page in Settings, with a ring and a graph of what you got done.
- Ticking off a reminder whose time is still ahead now asks first.
- Settings › Run in Background for Notifications: Day keeps delivering alerts after you close its window.
- The Up Next widget shows a timed reminder as its big card.

Fixes:

- Notifications fire on time after the Mac has slept: they now use a calendar date instead of a countdown that stops while the Mac sleeps.
- Time fields are the Mac’s own instead of wheels.
- Events open on click and can be dragged again.
- Month no longer hangs at some window widths.
- The Day view stays on its page when you jump to Today.
- What’s New follows the app’s language.

## 2.1.8 · iPhone and iPad

- Ticking off a reminder whose time is still ahead now asks first, so a tap by mistake does not close it early.
- A new Reminder Summary page in Settings.

Fixes:

- The reminder card is steadier: it no longer flickers.
- The Day view stays on its page when you jump to Today.
- What’s New comes with the app in ten languages and shows those notes when the website doesn’t answer within four seconds.

## 2.1.6 · iPhone and iPad

- Habits: any repeating reminder can be a habit. Set a weekly goal (for example 4 times a week) and Day tracks the current streak, the longest streak, how many days you did it and missed, and in how many weeks you met the goal.
- Forgiving streak: a day you skip on purpose is excused. It counts as neither done nor missed, so it does not break the streak.
- At the End of the Day: choose per reminder what Day does when the day is over — leave it open, mark it completed, or (for repeating reminders) skip it. Day applies this as of the day the reminder was due, when you open the app and in the refresh iOS allows after midnight. A day that ended while neither ran is settled the next time. Ticking a settled reminder back on is never undone again. The rules stay on this device.
- Values: log an amount per day on a habit's card (8 km, 20 min) with a unit, and see a line of the last 30 days.
- Weekly habit graph (Settings > Reminders > Habit Graph, off by default): replaces the 70-day square grid on a repeating reminder's card with one bar per week showing how much of it was done. Streak, done and missed figures stay.
- Today's habits sit at the top of the day's list.
- New Habits widget (small and medium): lists today's open habits, each with a button that ticks it off, as in the app.
- Find Free Time (Calendar menu, ⇧⌘F with a keyboard): a sheet lists the free stretches of the next five days, 8:00 to 20:00 and from now on today, for a length of 15 minutes to 2 hours. Tap a gap to start a new event at its beginning. Only this device's calendars count.
- Settings > What's New now opens the notes from Day's public site in the app, so a new version's notes show up without an app update. Offline, the notes bundled with the app show instead. Nothing about you is sent; the site only sees a normal web request.
- Habits and Find Free Time are translated into all ten languages.

## 2.1.6 · Mac

- Everything in iPhone and iPad 2.1.6: Habits, the Habits widget, Find Free Time (⇧⌘F) and What's New from the public site.
- Since Mac 2.1.3, also: pull down on a timeline or press ⌘R to refresh calendars and reminders (Refresh is in the View menu), and the Mac now keeps every view you have opened and warms the others after launch, so switching between Day, 3 Days, Week, Month and Year is a show, not a rebuild (median switch hitch measured 110 ms before, 39 ms now).
- Settings is one page, and the sidebar no longer lists single reminders.
- Settings… is in the Day menu.
- Settings › What’s New lists what changed in each version.
- Click “Nothing planned” on an empty day in Month to add an event.

Fixes:

- Search: the field takes everything you type. It used to collapse to a magnifier after the first letter. Escape still leaves search, and ⌘F focuses it.
- Month: the '+n more' list is a floating panel like the event card, so a click outside closes it and still reaches what is under it. Escape or a second click on the button also closes it, and a click on a row opens that event's card.
- The event card, the Month's '+n more' list and cards picked from Up Next, Reminders or Invitations open in front of the window and of sheets, not behind them.
- A swipe on a day's list no longer taps New Event. The top bar is one line that shrinks, with a single Today stepper, and clicks land where you aim.
- Up Next, Reminders and Invitations: a card picked from the list opens in front instead of hidden behind the sheet.
- The sidebar’s month stays at six weeks.
- An event’s date and time are separate fields.

## 2.1.5 · iPhone and iPad

- Pull down on a timeline to refresh your calendars and reminders.
- Swiping through a day's list in Month no longer taps New Event by mistake.
- Settings › What’s New lists what changed in each version.
- Tap “Nothing planned” on an empty day in Month to add an event.

Fixes:

- The next-event bubble no longer runs under search.

## 2.1.4 · iPhone and iPad

- Up Next: an overdue all-day reminder now shows its own title on the pill, instead of a blank label.

Fixes:

- Two calendars with the same name are no longer mixed up in menus and VoiceOver actions.

## 2.1.3 · iPhone and iPad

- Reminders: delete a list from its menu, groups with no list to show are hidden, and your list groups now follow your iCloud to your other devices.
- Turn Scheduled or another card back on and it returns to its place, not the end.
- Edit's list rows are tighter, so titles keep their room.
- Touch and hold an event or reminder in a list, then tap the popup to open it, with VoiceOver actions for the menu.
- The optional on-device model for Quick Add can now be downloaded in more regions.
- iPad: Settings is in the top bar, and ⌘1–5 switch views.

## 2.1.3 · Mac

- Groups of reminder lists sync through iCloud.
- Delete a reminder list, hide empty groups, and tighter rows in the lists.

Fixes:

- Qwen models download in mainland China too.
- Two calendars with the same name are no longer mixed up in menus.
- Up Next shows the title of an overdue all-day reminder.

## 2.1.2 · iPhone and iPad

- Quick Add understands a whole line (“Lunch with Anna tomorrow at 1”) and works on this device, with Apple Intelligence or a Qwen model.
- Reminders: show any list as a card, group lists, and choose the order of your lists.
- Reminder lists get a fitting emoji by themselves, synced through iCloud.
- Settings: Calendars and Reminders have their own pages, and permissions are shown the same way everywhere.
- The bottom bar is two bubbles, Reminders floats above it, and the views menu has a Settings row.

Fixes:

- Smaller fixes to the bottom bar, search and Up Next.

## 2.1.2 · Mac

- Mac: Settings opens in its own window, and Day remembers window size and calendar position.
- Mac: Month view fits more event text, shows details next to the event, and supports dragging events and scheduling reminders.
- Reminders: choose the list order and which lists show as cards, plus automatic list emoji.
- Settings: Calendars and Reminders have their own pages, and permissions are shown the same way everywhere.
- Quick Add runs on this Mac only: choose its engine (Automatic, Apple Intelligence, Qwen or Off), and Day offers to download the model.
- Group reminder lists: create, rename and fold groups.
- Settings › More › Bottom Bar: Auto, Expanded or Minimized. Reminders floats above the bar.
- Tooltips on the buttons, and Move to in an event’s right-click menu.

Fixes:

- The timeline ends above the bottom bar.
- Views switch at once.
- Toolbar buttons are no longer bright discs in Dark Mode.
- Smaller fixes to the bottom bar, search and Up Next.

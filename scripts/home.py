#!/usr/bin/env python3
"""Builds the home page in German (index.html) and English (en/index.html) from the texts below, so both always say the same.

Run `python3 scripts/home.py` after a change, then push and run `scripts/mirror-aiity.sh`.
Describe only what the version on the App Store does. Labels in quotation marks are the app's own, per language.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = "https://apps.apple.com/app/day-calendar/id6822896434"

# Every text is (German, English).
META = {
    "title": ("Day — Kalender für iPhone, iPad, Mac und Apple Watch", "Day — Calendar for iPhone, iPad, Mac and Apple Watch"),
    "description": ("Alles über Day: ein ruhiger Kalender mit deinen Erinnerungen und Gewohnheiten, Terminen in einem Satz, Widgets, Siri und Apple Watch. Er nutzt die Kalender, die du schon hast. Kein Konto, kein Tracking.",
                    "Everything about Day: a calm calendar with your reminders and habits, events in one sentence, widgets, Siri and Apple Watch. It uses the calendars you already have. No account, no tracking."),
    "h1": ("Dein Tag, auf einen Blick.", "Your day, at a glance."),
    "lead": ("Day zeigt die Kalender, die du schon hast, iCloud, Google, Exchange und andere, zusammen mit deinen Erinnerungen. Eine ruhige App für iPhone, iPad, Mac und Apple Watch.",
             "Day shows the calendars you already have, iCloud, Google, Exchange and more, together with your reminders. One calm app for iPhone, iPad, Mac and Apple Watch."),
    "fine": ("Ab iOS 18 oder macOS 15 (Apple-Chip) · 3 Tage kostenlos, dann einmal kaufen, kein Abo · Kein Day-Konto · Kein Tracking",
             "iOS 18 or macOS 15 (Apple silicon) and later · Free for 3 days, then buy once, no subscription · No Day account · No tracking"),
}

# The Quick Add example the visitor can play: button, what is typed, then the rows Day shows.
DEMO = {
    "h2": ("Schreib es, wie du es sagst.", "Write it the way you say it."),
    "p": ("Day macht aus einem Satz einen Termin oder eine Erinnerung und zeigt dir, was es verstanden hat.",
          "Day turns a sentence into an event or a reminder and shows you what it understood."),
    "try": ("Beispiel wählen", "Pick an example"),
    "items": [
        (("Essen", "Lunch"), ("Mittagessen mit Anna morgen um 13 Uhr", "Lunch with Anna tomorrow at 1pm"),
         ("Ereignis", "Event"), ("Mittagessen mit Anna", "Lunch with Anna"), ("Morgen, 13:00 – 14:00", "Tomorrow, 1:00 – 2:00 PM"), "orange"),
        (("Zahnarzt", "Dentist"), ("Zahnarzt am Freitag um 8:30", "Dentist on Friday at 8:30am"),
         ("Ereignis", "Event"), ("Zahnarzt", "Dentist"), ("Freitag, 8:30 – 9:30", "Friday, 8:30 – 9:30 AM"), "blue"),
        (("Packen", "Packing"), ("Für Lissabon packen morgen um 20 Uhr", "Pack for Lisbon tomorrow at 8pm"),
         ("Erinnerung", "Reminder"), ("Für Lissabon packen", "Pack for Lisbon"), ("Morgen, 20:00", "Tomorrow, 8:00 PM"), "teal"),
    ],
}

# The tiles under it: drawing, link to section (by position in SECTIONS), heading, text.
TILES = [
    ("habit", 4, ("Serien, die motivieren", "Streaks that keep you going"), ("Und ein Joker, wenn mal ein Tag ausfällt.", "And a free pass for the day you miss.")),
    ("widget", 5, ("Das Nächste auf dem Home-Bildschirm", "What's next on your Home Screen"), ("Widgets in jeder Größe, mit deinen Terminen.", "Widgets in every size, with your events.")),
    ("siri", 6, ("Frag einfach Siri", "Just ask Siri"), ("Auch auf der Apple Watch.", "On your Apple Watch too.")),
    ("leave", 8, ("Pünktlich losgehen", "Leave on time"), ("Day kennt den Weg und sagt Bescheid.", "Day knows the way and tells you.")),
    ("free", 9, ("Freie Zeit finden", "Find free time"), ("Die Lücken der nächsten fünf Tage.", "The gaps of the next five days.")),
]

# id, short name for the list of contents, heading, intro, pictures, [(heading, text)]
SECTIONS = [
    ("ansichten", "views", ("Ansichten", "Views"), ("Sechs Ansichten, eine Geste", "Six views, one gesture"),
     ("Zieh zwei Finger zusammen oder auseinander, und du kommst vom Tag bis zum Jahr. Die Ansicht folgt deinen Fingern.",
      "Pinch in or spread two fingers to get from a day to the whole year. The view follows your fingers."),
     [("iphone-overview", ("Wochenübersicht mit einer Karte je Tag", "Week Overview with a card for each day")), ("iphone-week", ("Woche mit Terminen als farbige Blöcke", "Week with events as colored blocks"))],
     [(("Tag, 3 Tage und Woche", "Day, 3 Days and Week"),
       ("Eine Zeitleiste mit roter Linie für jetzt. Zieh senkrecht zusammen oder auseinander, um die Stunden zu zoomen. Auf Wunsch stehen die Stunden einer zweiten Zeitzone daneben, und lange Namen drehen sich in schmalen Blöcken senkrecht.",
        "A timeline with a red line at now. Pinch up and down to zoom the hours. If you like, a second time zone's hours stand beside yours, and long names turn upright in narrow blocks.")),
      (("Wochenübersicht", "Week Overview"),
       ("Eine Karte für jeden Tag und eine für Erinnerungen ohne Datum. Zieh einen Eintrag auf einen anderen Tag, um ihn zu verschieben.",
        "A card for each day and one for reminders without a date. Drag an item onto another day to move it.")),
      (("Monat", "Month"),
       ("Punkte in den Kalenderfarben, darunter der gewählte Tag. Das (i) zeigt die Terminnamen in den Tagen. Auf dem iPhone klappst du den Monat nach oben auf die Woche zusammen, und die Liste bekommt den Platz.",
        "Dots in your calendars' colors, with the selected day underneath. The (i) shows event names in the days. On iPhone, drag the month up to fold it to one week and give the list the room.")),
      (("Jahr", "Year"),
       ("Zwölf Monate auf einer Seite. Tippe auf einen Monat, um ihn zu öffnen. In den Einstellungen wählst du, welche Ansichten Day überhaupt anbietet.",
        "Twelve months on one page. Tap a month to open it. In Settings you choose which views Day offers at all."))]),

    ("termine", "events", ("Termine", "Events"), ("Anlegen, verschieben, rückgängig machen", "Create, move, undo"),
     ("Day liest und schreibt die Kalender auf deinem Gerät. Was du änderst, zeigt jede andere Kalender-App auch.",
      "Day reads and writes the calendars on your device. Whatever you change shows in every other calendar app too."),
     [("iphone-event", ("Karte eines Termins mit Route und Karte", "An event's card with directions and a map")), ("iphone-day", ("Tagesansicht mit Zeitleiste", "Day view with its timeline"))],
     [(("Verschieben per Ziehen", "Drag to move"),
       ("Halte einen Termin und zieh ihn auf eine andere Zeit oder oben auf einen anderen Tag. Halte eine freie Stelle für einen neuen Termin. „Widerrufen“ erscheint danach für ein paar Sekunden.",
        "Touch and hold an event, then drag it to another time, or up onto another day. Hold an empty spot for a new event. Undo shows for a few seconds afterwards.")),
      (("Eine Karte, alles Wichtige", "One card with what matters"),
       ("Zeit, Ort mit Karte, Gäste und ihre Antworten, Notizen, ein eigenes Foto. Der große Knopf ist das, was du jetzt brauchst: Teilnehmen oder Route. Links zu Zoom, Meet, Teams und Webex öffnen in ihrer App.",
        "Time, place with a map, guests and their answers, notes, a photo of your own. The big button is what you need now: Join or Directions. Zoom, Meet, Teams and Webex links open in their own app.")),
      (("Wiederholungen und Zeitzonen", "Repeats and time zones"),
       ("Ändere nur einen Termin einer Serie oder alle künftigen. Termine aus anderen Zeitzonen zeigen ihre eigene Zeit unter deiner.",
        "Change just one event of a series or all future ones. Events in another time zone show their own time under yours.")),
      (("Einladungen", "Invitations"),
       ("Offene Einladungen sind gestrichelt umrandet und stehen gesammelt unter dem Papierflieger. Beantwortet werden sie in Apples eigener Ansicht.",
        "Unanswered invitations have a dashed outline and are gathered under the paper plane. You answer them in Apple's own view.")),
      (("Umwandeln", "Convert"),
       ("Aus einem Termin wird eine Erinnerung und umgekehrt, mit Titel, Notizen, Wiederholung und Foto. Day sagt vorher, was dabei nicht mitkommt.",
        "An event becomes a reminder and the other way round, with title, notes, repeat and photo. Day says beforehand what can't come along.")),
      (("Vorlagen und Favoriten", "Templates and Favorites"),
       ("Speichere, was du oft anlegst, samt Länge, Kalender, Hinweisen und Ort. Mit dem Stern findest du wichtige Termine und Erinnerungen sofort wieder.",
        "Save what you create often, with its length, calendar, alerts and place. Star the events and reminders you want to find again at once."))]),

    ("schnell", "quick-add", ("Schnell hinzufügen", "Quick Add"), ("Ein Satz genügt", "One sentence is enough"),
     ("Schreib oder sprich „Mittagessen mit Anna morgen um 13 Uhr“. Day zeigt, was es verstanden hat, bevor etwas angelegt wird.",
      "Type or say “Lunch with Anna tomorrow at 1pm”. Day shows what it understood before anything is added."),
     [("iphone-quickadd", ("Schnell hinzufügen mit einem erkannten Satz", "Quick Add with a sentence it understood"))],
     [(("Termin oder Erinnerung", "Event or reminder"),
       ("Ein Schalter oben wechselt zwischen beiden, und was du getippt hast, bleibt stehen. „Benutzerdefiniert“ öffnet das ganze Formular, schon ausgefüllt.",
        "A switch at the top changes between the two and keeps what you typed. “Custom” opens the full form, already filled in.")),
      (("Mehrere auf einmal", "Several at once"),
       ("Schreib eine Erinnerung pro Zeile. Day macht daraus eine vorübergehende Liste, die verschwindet, sobald alles abgehakt ist.",
        "Write one reminder per line. Day makes a temporary list that goes away once everything is ticked off.")),
      (("Verstanden auf deinem Gerät", "Understood on your device"),
       ("Datum und Uhrzeit liest Day immer. Mit Apple Intelligence, oder einem Qwen-Modell, das du einmal lädst, erkennt es auch Titel, Ort, Dauer und Wiederholung. Nichts davon verlässt dein Gerät.",
        "Day always reads the date and time. With Apple Intelligence, or a Qwen model you download once, it also finds the title, place, length and repeat. None of it leaves your device.")),
      (("Diktieren", "Dictation"),
       ("Über das Mikrofon mit Apples Spracherkennung oder einem optionalen Modell auf dem Gerät, das die Sprache selbst erkennt.",
        "Through the microphone, with Apple's speech recognition or an optional on-device model that detects the language by itself."))]),

    ("erinnerungen", "reminders", ("Erinnerungen", "Reminders"), ("Erinnerungen, direkt im Kalender", "Reminders, right in the calendar"),
     ("Day zeigt die Erinnerungen aus Apples Erinnerungen-App neben deinen Terminen. Hakst du eine ab, ist sie auch dort erledigt. Das ist aus, bis du es einschaltest.",
      "Day shows the reminders from Apple's Reminders app beside your events. Tick one off and it's done there too. This is off until you turn it on."),
     [("iphone-reminders", ("Erinnerungen mit Heute, Geplant, Alle und deinen Listen", "Reminders with Today, Scheduled, All and your lists")), ("iphone-reminder", ("Karte einer Erinnerung", "A reminder's card"))],
     [(("Listen auf deine Art", "Lists your way"),
       ("Heute, Geplant, Alle und Erledigt als Karten, dazu jede Liste, die du magst. Sortiere sie, fasse sie in eigenen Gruppen zusammen und gib ihnen ein Emoji. Eine ganze Liste kann im Kalender als ein Eintrag mit Fortschritt stehen.",
        "Today, Scheduled, All and Completed as cards, plus any list you like. Sort them, put them in groups of your own and give them an emoji. A whole list can stand in the calendar as one entry with its progress.")),
      (("Überfälliges bleibt sichtbar", "Overdue stays in sight"),
       ("Was du nicht abgehakt hast, wandert mit zu heute und steht oben. Wiederkehrendes kannst du überspringen oder ab heute neu zählen lassen.",
        "What you haven't ticked off comes along to today and stands first. Skip a repeating reminder, or have it count anew from today.")),
      (("Mitteilungen, die ankommen", "Alerts that arrive"),
       ("Zur Uhrzeit und auf Wunsch vorher, mit Erledigt und Schlummern. Dazu eine Übersicht am Morgen und eine am Abend mit dem, was noch offen ist.",
        "At the time and, if you like, before it, with Mark as Completed and Snooze. Plus a summary in the morning and one in the evening of what's still open.")),
      (("Dringend", "Urgent"),
       ("Klingelt wie ein Wecker, auch im Fokus und bei stummem iPhone. Auf iPhone und iPad ab iOS 26.",
        "Rings like an alarm, through Focus and the silent switch. On iPhone and iPad with iOS 26 or later.")),
      (("An einem Ort", "At a place"),
       ("Lass dich erinnern, wenn du irgendwo ankommst oder losgehst.", "Be reminded when you arrive somewhere or leave.")),
      (("Erinnerungs-Überblick", "Reminder Summary"),
       ("Wie viel du geschafft hast, wie viel davon pünktlich, und in welchen Listen.",
        "How much you got done, how much of it on time, and in which lists."))]),

    ("gewohnheiten", "habits", ("Gewohnheiten", "Habits"), ("Gewohnheiten, die verzeihen", "Habits that forgive"),
     ("Jede wiederkehrende Erinnerung kann eine Gewohnheit sein. Ihre Karte zeigt deine Serie, deine beste Serie und die letzten Tage als Kette.",
      "Any repeating reminder can be a habit. Its card shows your streak, your best run and the last days as a chain."),
     [("iphone-habit", ("Karte einer Gewohnheit mit Serie", "A habit's card with its streak"))],
     [(("Ziele und Joker", "Goals and free passes"),
       ("Setz ein Wochenziel, etwa viermal pro Woche, oder erlaube dir einen Joker. Wer bewusst überspringt, verliert seine Serie nicht.",
        "Set a weekly goal, say four times a week, or allow yourself a free pass. Skip a day on purpose and your streak stays.")),
      (("Mehrmals am Tag", "Several times a day"),
       ("Zwei- bis zwölfmal, mit einem Ring, der sich füllt. „Erinnern alle“ stupst dich bis 21 Uhr an, solange noch etwas fehlt.",
        "Two to twelve times, with a ring that fills. “Remind Every” nudges you until 9 pm while something is missing.")),
      (("Werte", "Values"),
       ("Halte eine Zahl fest, 8 km oder 20 Minuten, und sieh den Verlauf der letzten 30 Tage.",
        "Log a number, 8 km or 20 minutes, and see the last 30 days as a line.")),
      (("Wenn nicht erledigt", "If Not Done"),
       ("Du entscheidest, was am Ende des Tages passiert: offen lassen, erledigen oder überspringen.",
        "You decide what happens at the end of the day: leave it open, complete it or skip it."))]),

    ("widgets", "widgets", ("Widgets", "Widgets"), ("Das Nächste, ohne die App zu öffnen", "What's next, without opening the app"),
     ("In den Einstellungen siehst du jedes Widget mit deinen eigenen Terminen, samt Anleitung zum Hinzufügen.",
      "Settings shows every widget with your own events, and how to add it."),
     [("iphone-widgets", ("Die Widgets von Day in den Einstellungen", "Day's widgets in Settings"))],
     [(("Als Nächstes", "Up Next"),
       ("Was gerade läuft oder als Nächstes kommt, mit Teilnehmen und Route. Von klein bis groß, ab iOS 27 auch im hohen Format mit Monat, dazu auf dem Sperrbildschirm.",
        "What's on now or next, with Join and Directions. From small to large, on iOS 27 also in the tall size with the month, and on the Lock Screen.")),
      (("Monat und Diese Woche", "Month and This Week"),
       ("Der Monat mit Punkten oder Terminnamen, die Woche in Spalten mit Pfeilen zum Blättern.",
        "The month with dots or event names, the week in columns with arrows to page through.")),
      (("Tageszähler", "Days Counter"),
       ("Die Tage bis zu einem Termin oder seitdem, in vier Stilen und auf Wunsch mit deinem Foto dahinter.",
        "The days until an event or since it, in four styles and, if you like, with your photo behind it.")),
      (("Datum und Erinnerungen", "Date and Reminders"),
       ("Das heutige Datum wie das Symbol von Day, und offene Erinnerungen auf dem Sperrbildschirm. In „Als Nächstes“ hakst du sie direkt im Widget ab.",
        "Today's date like Day's icon, and open reminders on the Lock Screen. In Up Next you tick them off right in the widget.")),
      (("Uhr und Digitaluhr", "Clock and Digital Clock"),
       ("Die nächsten Stunden auf einem Zifferblatt, jeder Termin dort, wo der Stundenzeiger dann steht, oder die Uhrzeit in großen Ziffern über einem Streifen der nächsten Stunden. In der Mitte steht, was gerade läuft oder als Nächstes kommt.",
        "The next hours on a clock face, each event where the hour hand will be, or the time in large numerals over a strip of the coming hours. The middle says what's on now or next.")),
      (("Live-Aktivität", "Live Activity"),
       ("Ein Countdown auf dem Sperrbildschirm, in der Dynamic Island und im Smart-Stapel der Apple Watch.",
        "A countdown on the Lock Screen, in the Dynamic Island and in the Apple Watch's Smart Stack.")),
      (("Kontrollzentrum und Action-Taste", "Control Center and Action button"),
       ("„Neues Ereignis“ und „Heute“ mit einem Druck.", "New Event and Today with one press."))]),

    ("siri", "siri", ("Siri & KI", "Siri & AI"), ("Sag es einfach", "Just say it"),
     ("Siri und Kurzbefehle sagen dir, was ansteht, und legen Termine und Erinnerungen an.",
      "Siri and Shortcuts tell you what's coming up and add events and reminders."),
     [],
     [(("Fragen", "Ask"),
       ("„Was steht heute in Day an“, „Was steht in Day als Nächstes an“, „Welche Erinnerungen habe ich in Day“. Auch auf der Apple Watch.",
        "“What's on today in Day”, “What's next in Day”, “What reminders do I have in Day”. On the Apple Watch too.")),
      (("Anlegen", "Add"),
       ("„Eine Erinnerung in Day hinzufügen“, dann ein ganzer Satz mit Zeit. Auch Abhaken und Überspringen gehen per Stimme.",
        "“Add a reminder in Day”, then a whole sentence with its time. You can tick off and skip by voice as well.")),
      (("Siri-Codewort", "Siri Code Word"),
       ("Wähle ein eigenes Wort. Sag es und dann deinen Satz, und Day erkennt selbst, ob es ein Termin oder eine Erinnerung ist.",
        "Pick a word of your own. Say it, then your sentence, and Day tells an event from a reminder by itself.")),
      (("Lange Notizen, kurz gefasst", "Long notes, kept short"),
       ("Mit Apple Intelligence steht über langen Notizen eine Zusammenfassung in ein, zwei Zeilen, erstellt auf deinem Gerät.",
        "With Apple Intelligence, long notes get a summary of a line or two, made on your device."))]),

    ("kalender", "calendars", ("Feiertage & Abos", "Holidays & more"), ("Mehr als deine eigenen Kalender", "More than your own calendars"),
     ("Alles hier ist aus, bis du es hinzufügst, und erscheint dann auch in „Als Nächstes“ und den Widgets.",
      "All of this is off until you add it, and then shows in Up Next and the widgets too."),
     [],
     [(("Feiertage und Schulferien", "Public and school holidays"),
       ("Für ein Land oder eine Region, mit Daten von OpenHolidaysAPI.org. Die Namen können direkt unter dem Datum stehen.",
        "For a country or one of its regions, with data from OpenHolidaysAPI.org. Names can stand right under the date.")),
      (("Religiöse Feiertage", "Religious holidays"),
       ("Christlich, orthodox, jüdisch, islamisch, hinduistisch oder buddhistisch.", "Christian, Orthodox, Jewish, Islamic, Hindu or Buddhist.")),
      (("Chinesischer Almanach", "Chinese almanac"),
       ("Das Datum im Mondkalender und wofür der Tag gut ist, auf Wunsch auf deinem Gerät übersetzt.",
        "The lunar date and what the day is good for, translated on your device if you like.")),
      (("Abonnierte Kalender", "Subscribed calendars"),
       ("Füg einen webcal- oder https-Link hinzu, etwa für Spielpläne. Die Termine sind nur zum Lesen.",
        "Add a webcal or https link, for a match schedule, say. Its events are read-only."))]),

    ("wege", "travel", ("Orte & Hinweise", "Places & alerts"), ("Rechtzeitig da sein", "Be there on time"),
     ("", ""),
     [],
     [(("Aufbruch-Hinweise", "Leave-By Alerts"),
       ("Wähle einen Ort aus Apple Karten, und Day sagt dir, wann du losmusst: mit dem Auto, zu Fuß oder mit Bus und Bahn. Dafür braucht es deinen Standort nur, solange du die App verwendest.",
        "Pick a place from Apple Maps and Day tells you when to leave, by car, on foot or by public transport. It needs your location only while you use the app.")),
      (("Hinweise nach deinem Plan", "Alerts on your terms"),
       ("So viele pro Termin, wie du magst. Bei ganztägigen Terminen wählst du Tag und Uhrzeit frei.",
        "As many per event as you like. For all-day events you choose the day and the time freely.")),
      (("Deine Karten, dein Browser", "Your maps, your browser"),
       ("Routen in Apple Karten, Google Maps, Waze oder Citymapper, Links im Browser deiner Wahl.",
        "Directions in Apple Maps, Google Maps, Waze or Citymapper, links in the browser you choose."))]),

    ("planen", "planning", ("Finden & teilen", "Find & share"), ("Den Überblick behalten", "Keep the overview"),
     ("", ""),
     [],
     [(("Suchen", "Search"),
       ("Über Titel, Ort, Notizen, Gäste und Kalender. „Anna Café“ findet das Mittagessen mit Anna im Café Luna.",
        "Through titles, places, notes, guests and calendars. “Anna Café” finds lunch with Anna at Café Luna.")),
      (("Freie Zeit finden", "Find Free Time"),
       ("Zeigt die Lücken der nächsten fünf Tage in der Länge, die du brauchst. Ein Tipp legt dort einen Termin an.",
        "Lists the gaps of the next five days in the length you need. A tap starts an event there.")),
      (("Teilen", "Share"),
       ("Einen Tag oder eine Woche als Bild oder Text, oder nur, wann du frei bist. Titel lassen sich verbergen.",
        "A day or a week as a picture or as text, or only when you're free. Titles can be hidden.")),
      (("Zeitreise", "Rewind"),
       ("Die letzten zwölf Monate auf einen Blick, jeder Tag mit einem Ring in den Farben seiner Kalender und Listen. Ein Tipp zeigt, was an dem Tag war: Termine mit ihren Fotos und abgehakte Erinnerungen. Unter Einstellungen → Rückblick.",
        "The last twelve months at a glance, each day ringed in the colours of its calendars and lists. A tap shows what happened that day: its events with their photos and the reminders ticked off. Under Settings → Looking Back.")),
      (("Wochenrückblick", "Week in Review"),
       ("Verplante Stunden je Kalender, dein vollster Tag und erledigte Erinnerungen, zwölf Wochen zurück.",
        "Scheduled hours per calendar, your busiest day and reminders done, twelve weeks back."))]),
]

DEVICES = {
    "nav": ("Geräte", "Devices"), "h2": ("Auf jedem Gerät zu Hause", "At home on every device"),
    "items": [
        ("iPad", ("Terminnamen in jedem Tag des Monats, sieben volle Spalten in der Woche und links eine Seitenleiste mit Monat, Favoriten, Erinnerungen und deinen Kalendern. In allen Ausrichtungen, in Split View und Stage Manager, mit Tastaturkürzeln, die du ändern kannst.",
                  "Event names in every day of the month, seven full columns in the week, and a sidebar with the month, Favorites, Reminders and your calendars. In every orientation, Split View and Stage Manager, with keyboard shortcuts you can change."),
         "ipad-month", ("Monat auf dem iPad mit Terminnamen", "Month on iPad with event names")),
        ("Mac", ("Eine Mac-App mit Menüleiste, eigenem Einstellungsfenster, Rechtsklick-Menüs und Widgets auf dem Schreibtisch. Auf Wunsch steht der nächste Termin oben in der Menüleiste, auch wenn Day beendet ist, und ⌃⌥N öffnet „Schnell hinzufügen“ aus jeder App.",
                 "A Mac app with a menu bar, its own Settings window, right-click menus and desktop widgets. If you like, the next event stands in the Mac's menu bar, even after you quit Day, and ⌃⌥N opens Quick Add from any app."),
         "mac-month", ("Monat in der Mac-App mit Seitenleiste", "Month in the Mac app with its sidebar")),
    ],
    "small": [
        (("Apple Watch", "Apple Watch"),
         ("Deine Agenda für heute und die nächsten zwei Tage, mit Details. Sprich oder schreib eine Zeile, um etwas anzulegen; dein iPhone speichert es. Komplikationen zeigen den nächsten Termin, die nächste Erinnerung zum Abhaken, den Tageszähler, das Datum und wie weit der Tag ist.",
          "Your agenda for today and the next two days, with details. Say or type a line to add something; your iPhone saves it. Complications show the next event, the next reminder to tick off, the Days Counter, the date and how far the day has come.")),
        (("iPhone Duo", "iPhone Duo"),
         ("Aufgeklappt nutzt Day den ganzen Bildschirm, mit den Terminen des Tages neben dem Monat.",
          "Unfolded, Day uses the whole screen, with the day's events beside the month.")),
    ],
}

KEYS = {
    "h3": ("Tastaturkürzel auf dem Mac", "Keyboard shortcuts on the Mac"),
    "note": ("Auf dem iPad gehören zu T und den Pfeilen jeweils ⌘ dazu. Alle Kürzel zum Kalender kannst du in den Einstellungen ändern.",
             "On iPad, T and the arrows take ⌘ as well. You can change the calendar's shortcuts in Settings."),
    "rows": [("⌘N", ("Neues Ereignis", "New Event")), ("⌘F", ("Suchen", "Search")), ("T", ("Heute", "Today")), ("← →", ("Zurück und weiter", "Previous and next")),
             ("⌘1 – ⌘6", ("Ansichten", "Views")), ("⇧⌘F", ("Freie Zeit finden", "Find Free Time")), ("⇧⌘L", ("Favoriten", "Favorites")),
             ("⌘R", ("Aktualisieren", "Refresh")), ("⌘+ ⌘− ⌘0", ("Zoomen", "Zoom")), ("⌘,", ("Einstellungen", "Settings"))],
}

PERSONAL = ("anpassen", "customize", ("Anpassen", "Make it yours"), ("So, wie du es magst", "The way you like it"), ("", ""), [],
    [(("Zwei Designs", "Two designs"),
      ("Klassisch oder Editorial: warmes Papier, Monatsnamen, Daten und Uhrzeiten in Serifenschrift und feine Haarlinien statt gefüllter Kästen. Widgets und die Apple Watch folgen deiner Wahl. Unter Einstellungen → Darstellung → Design.",
       "Classic or Editorial: warm paper, serif month names, dates and times, and fine hairlines instead of filled boxes. Widgets and the Apple Watch follow your choice. Under Settings → Appearance → Design.")),
     (("Neue Einträge", "New items"),
      ("Lege Standardkalender, Standardliste, Dauer und Hinweise einmal fest.", "Set the default calendar and list, the length and the alerts once.")),
     (("Aussehen", "Looks"),
      ("Neun Akzentfarben, hell und dunkel, Blätter in Liquid Glass oder deckend, und das heutige Datum als App-Symbol.", "Nine accent colors, light and dark, sheets in Liquid Glass or solid, and today's date as the app icon.")),
     (("Bedienung", "Feel"),
      ("Wie schnell Halten und Ziehen reagieren, und ob das iPhone dabei fühlbar antwortet.", "How quickly touch and hold and dragging react, and whether your iPhone answers with a tap.")),
     (("Überall gleich", "The same everywhere"),
      ("Mit iCloud-Sync folgen Einstellungen, Favoriten, Vorlagen und Fotos auf deine anderen Geräte.", "With iCloud Sync, settings, favorites, templates and photos follow to your other devices.")),
     (("Zehn Sprachen", "Ten languages"),
      ("Deutsch, Englisch, Chinesisch (vereinfacht und traditionell), Japanisch, Koreanisch, Französisch, Spanisch, Italienisch und brasilianisches Portugiesisch.",
       "English, German, Simplified and Traditional Chinese, Japanese, Korean, French, Spanish, Italian and Brazilian Portuguese.")),
     (("Bedienungshilfen", "Accessibility"),
      ("VoiceOver mit eigenen Aktionen, etwa zum Verschieben um 15 Minuten, große Schrift und reduzierte Bewegung.", "VoiceOver with actions of its own, such as moving by 15 minutes, large text and reduced motion."))])

PRIVACY = {
    "nav": ("Privatsphäre", "Privacy"), "h2": ("Privat von Grund auf", "Private from the ground up"),
    "points": [
        ("Deine Termine bleiben in deinen Kalendern. Day hat keinen Server für sie und kein Konto.", "Your events stay in your calendars. Day has no server for them and no account."),
        ("Keine Werbung, keine Analyse, kein Tracking.", "No ads, no analytics, no tracking."),
        ("Sprachmodelle laufen auf deinem Gerät. Nur Apples Spracherkennung nutzt je nach Gerät und Sprache Apples Server.", "Language models run on your device. Only Apple's speech recognition may use Apple's servers, depending on the device and language."),
        ("Von unserem Server lädt Day nur Dateien: Neuigkeiten, wenn du sie nutzt, Feiertage, und vor oder nach der Testzeit einen Schalter, der Day für alle freischalten kann.",
         "Day only downloads files from our server: release notes, holidays if you use them, and, before or after the trial, a switch that can unlock Day for everyone."),
        ("Nur der Zugriff auf deine Kalender ist nötig. Erinnerungen, Standort, Mikrofon und Mitteilungen sind freiwillig.", "Only access to your calendars is needed. Reminders, location, the microphone and notifications are optional."),
    ],
    "more": ("Alles Weitere steht in der <a href=\"privacy.html\">Datenschutzerklärung</a>.", "The <a href=\"privacy.html\">privacy policy</a> has the rest."),
}

HELP = [
    (("Was kostet Day?", "What does Day cost?"),
     ("Day lädst du kostenlos. Wenn du zum ersten Mal etwas anlegst oder änderst, kannst du 3 Tage kostenlos alles nutzen. Danach bleiben Kalender und Erinnerungen lesbar; zum Anlegen, Ändern und Abhaken, für die Widgets, Siri und die Apple Watch brauchst du Day Lifetime, einen einmaligen In-App-Kauf. Kein Abo, nichts wird automatisch abgebucht, Familienfreigabe inklusive. Hast du Day früher als Kauf-App gekauft, gehört dir weiterhin alles, ohne weitere Kosten. Unter Einstellungen → Info → „Day freischalten“ findest du auch „Käufe wiederherstellen“.",
      "Day is free to download. The first time you add or change something, you can use everything free for 3 days. After that your calendar and reminders stay readable; adding, changing and ticking off, the widgets, Siri and Apple Watch need Day Lifetime, a one-time in-app purchase. No subscription, nothing is charged by itself, Family Sharing included. If you bought Day as a paid app before, everything stays yours at no extra cost. Settings → About → Unlock Day also has Restore Purchases.")),
    (("Day zeigt keine oder nicht alle Termine.", "Day shows no events, or not all of them."),
     ("Day braucht vollen Zugriff auf deine Kalender: iOS-Einstellungen → Datenschutz &amp; Sicherheit → Kalender → Day → „Voller Zugriff“. In Day wählst du unter Einstellungen → Kalender → „Angezeigte Kalender“, was erscheint.",
      "Day needs full access to your calendars: iOS Settings → Privacy &amp; Security → Calendars → Day → Full Access. In Day, choose what shows under Settings → Calendars → Shown Calendars.")),
    (("Wie füge ich einen Google- oder Exchange-Kalender hinzu?", "How do I add a Google or Exchange calendar?"),
     ("Richte das Konto in den iOS-Einstellungen unter Apps → Kalender → Kalenderaccounts ein, auf dem Mac unter Systemeinstellungen → Internetaccounts. Day zeigt es danach automatisch.",
      "Set up the account in iOS Settings under Apps → Calendar → Calendar Accounts, or on the Mac in System Settings → Internet Accounts. Day then shows it by itself.")),
    (("Wie sehe ich meine Erinnerungen in Day?", "How do I see my reminders in Day?"),
     ("Schalte unter Einstellungen → Erinnerungen „Erinnerungen anzeigen“ ein und wähle die Listen. Erinnerungen mit Datum erscheinen dann im Kalender.",
      "Turn on Show Reminders under Settings → Reminders and pick the lists. Reminders with a date then show in the calendar.")),
    (("Warum fehlen meine Gruppen aus Erinnerungen?", "Why are my groups from Reminders missing?"),
     ("Apple gibt Gruppen, Tags und Unteraufgaben nicht an andere Apps weiter. Day hat deshalb eigene Gruppen; sie ändern nichts in Erinnerungen.",
      "Apple doesn't share groups, tags or subtasks with other apps. Day therefore has groups of its own; they change nothing in Reminders.")),
    (("Brauche ich Apple Intelligence?", "Do I need Apple Intelligence?"),
     ("Nein. Datum und Uhrzeit versteht Day immer. Für mehr Details ohne Apple Intelligence lädst du unter Einstellungen → KI &amp; Siri einmal ein Qwen-Modell, das auf deinem Gerät läuft.",
      "No. Day always understands dates and times. For more detail without Apple Intelligence, download a Qwen model once under Settings → AI &amp; Siri; it runs on your device.")),
    (("Ich bekomme Hinweise doppelt oder gar nicht.", "I get alerts twice, or not at all."),
     ("Erlaube Day Mitteilungen in den iOS-Einstellungen. Unter Einstellungen → Kalender → „Ereignis-Hinweise“ legst du fest, ob Day auch bei Terminen meldet, die schon einen eigenen Hinweis haben.",
      "Allow notifications for Day in iOS Settings. Under Settings → Calendars → Event Alerts you decide whether Day also notifies for events that have an alert of their own.")),
    (("Wie bleiben meine Geräte auf demselben Stand?", "How do my devices stay in step?"),
     ("Termine und Erinnerungen gleicht das jeweilige Konto ab, etwa iCloud oder Google. Einstellungen, auch die Auswahl der Kalender, folgen mit Einstellungen → Allgemein → „iCloud-Sync“.",
      "Events and reminders sync through their account, such as iCloud or Google. Settings, including which calendars show, follow with Settings → General → iCloud Sync.")),
    (("Was kostet Day?", "What does Day cost?"),
     ("Du kaufst Day einmal im App Store, ohne Abo. Der Kauf gilt für iPhone, iPad, Mac und Apple Watch. Den Preis in deinem Land zeigt der App Store.",
      "You buy Day once on the App Store, with no subscription. The purchase covers iPhone, iPad, Mac and Apple Watch. The App Store shows the price in your country.")),
]


def build(lang):
    n = 0 if lang == "de" else 1
    base = "" if lang == "de" else "../"
    other = "en/" if lang == "de" else "../"
    t = lambda pair: pair[n]
    sid = lambda s: s[0] if lang == "de" else s[1]
    w = {"skip": ("Zum Inhalt", "Skip to content"), "features": ("Funktionen", "Features"), "help": ("Hilfe", "Help"), "privacy": ("Datenschutz", "Privacy"),
         "get": ("Im App Store laden", "Download on the App Store"), "see": ("Was Day kann", "See what it does"), "toc": ("Auf dieser Seite", "On this page"),
         "news": ("Neuigkeiten", "What's New"), "contact": ("Kontakt", "Contact"), "imprint": ("Impressum", "Legal notice"), "now": ("Jetzt", "Now"),
         "cta": ("Hol dir deinen Tag zurück.", "Get your day back.")}
    size = {"ipad-month": (1600, 1200), "mac-month": (1600, 1000)}

    def img(name, alt, lazy=True):
        path = f"images/de/{name}.jpg" if lang == "de" else f"images/{name}.jpg"
        wd, ht = size.get(name, (506, 1100))
        return f'<img src="{base}{path}" width="{wd}" height="{ht}" alt="{t(alt)}"{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>'

    def phone(name, alt, lazy=True):
        return f'<div class="phone">{img(name, alt, lazy)}</div>'

    def dot(text):  # The full stop is Day's red dot.
        return text[:-1] + '<span class="dot">.</span>' if text.endswith(".") else text

    def points(items):
        return '<dl class="points">' + "".join(f"<div><dt>{t(h)}</dt><dd>{t(p)}</dd></div>" for h, p in items) + "</dl>"

    flips = {"n": 0}

    def section(s):
        intro = f'<p class="intro">{t(s[4])}</p>' if t(s[4]) else ""
        head = f'<h2 id="{sid(s)}-h">{t(s[3])}</h2>{intro}'
        if s[5]:
            flips["n"] += 1
            cls = "split" + (" flip" if flips["n"] % 2 == 0 else "") + (" pair" if len(s[5]) > 1 else "")
            body = f'<div class="{cls}"><div class="phones">{"".join(phone(*p) for p in s[5])}</div><div>{head}{points(s[6])}</div></div>'
        else:
            body = head + points(s[6]).replace('class="points"', 'class="points cards"')
        return f'''    <section id="{sid(s)}" class="part" aria-labelledby="{sid(s)}-h"><div class="wrap">{body}</div></section>
'''

    ids = {"devices": ("geraete", "devices")[n], "privacy": ("privat", "private")[n], "help": ("hilfe", "help")[n]}
    toc = [(sid(s), t(s[2])) for s in SECTIONS] + [(ids["devices"], t(DEVICES["nav"])), (sid(PERSONAL), t(PERSONAL[2])), (ids["privacy"], t(PRIVACY["nav"])), (ids["help"], t(w["help"]))]
    devices = "".join(f'<figure class="device"><div class="screen">{img(pic, alt)}</div><figcaption><h3>{name}</h3><p>{t(text)}</p></figcaption></figure>' for name, text, pic, alt in DEVICES["items"])
    keys = "".join(f"<div><dt>{' '.join(f'<kbd>{k}</kbd>' if k != '–' else k for k in combo.split(' '))}</dt><dd>{t(what)}</dd></div>" for combo, what in KEYS["rows"])
    faq = "".join(f"<details><summary>{t(q)}</summary><p>{t(a)}</p></details>" for q, a in HELP)

    art = {
        "habit": f'<div class="streak"><p><b>7</b> {("Tage in Folge", "days in a row")[n]}</p><ol>{"<li></li>" * 7}<li class="today"></li></ol></div>',
        "widget": f'<div class="mini"><p class="mini-date"><span data-weekday>{("Mi", "Wed")[n]}</span> <b data-day>16</b></p><p class="mini-card"><small>{t(w["now"])}</small><b>{("Fokuszeit", "Focus time")[n]}</b><span>{("bis 11:30", "until 11:30 AM")[n]}</span></p></div>'
                  f'<div class="mini wide"><p class="row blue"><b>{("Design-Review", "Design review")[n]}</b><span>{("14:00 · Studio 2", "2:00 PM · Studio 2")[n]}</span></p><p class="row orange"><b>{("Mittagessen mit Anna", "Lunch with Anna")[n]}</b><span>{("12:30 · Café Luna", "12:30 PM · Café Luna")[n]}</span></p><p class="row green"><b>{("Laufen", "Run")[n]}</b><span>{("18:30", "6:30 PM")[n]}</span></p></div>',
        "siri": f'<p class="say">{("„Was steht heute in Day an?“", "“What’s on today in Day?”")[n]}</p>',
        "leave": f'<div class="route"><span>{("Los um 13:35", "Leave at 1:35")[n]}</span><i></i><span>{("Studio 2, 14:00", "Studio 2, 2:00")[n]}</span></div>',
        "free": f'<div class="gaps" aria-hidden="true"><i style="--w:2"></i><em style="--w:3">{("45 Min.", "45 min")[n]}</em><i style="--w:1.6"></i><em style="--w:4">{("1 Std.", "1 hr")[n]}</em><i style="--w:2.4"></i></div>',
    }
    tiles = "".join(f'<li class="tile {kind}"><a href="#{sid(SECTIONS[at])}"><div class="art">{art[kind]}</div><h3>{t(h)}</h3><p>{t(p)}</p></a></li>' for kind, at, h, p in TILES)
    first = DEMO["items"][0]
    buttons = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-say="{t(say)}" data-kind="{t(kind)}" data-title="{t(title)}" data-when="{t(when)}" data-color="{color}">{t(label)}</button>'
                      for i, (label, say, kind, title, when, color) in enumerate(DEMO["items"]))
    nl = "\n"
    return f'''<!doctype html>
<!-- Built by scripts/home.py: change the texts there. -->
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t(META["title"])}</title>
  <meta name="description" content="{t(META["description"])}">
  <meta name="color-scheme" content="light dark">
  <meta property="og:title" content="{t(META["title"])}">
  <meta property="og:description" content="{t(META["description"])}">
  <link rel="alternate" hreflang="{"en" if lang == "de" else "de"}" href="{other}">
  <link rel="icon" href="{base}images/icon.png">
  <link rel="stylesheet" href="{base}site.css">
  <link rel="stylesheet" href="{base}home.css">
</head>
<body class="home">
  <a class="skip" href="#main">{t(w["skip"])}</a>
  <header class="top"><div class="wrap bar"><a class="brand" href="./"><img src="{base}images/icon.png" width="32" height="32" alt="">Day</a><nav aria-label="Navigation"><a href="#{sid(SECTIONS[0])}">{t(w["features"])}</a><a href="#{ids["devices"]}">{t(DEVICES["nav"])}</a><a href="{base}changelog/{"de/" if lang == "de" else ""}">{t(w["news"])}</a><a href="#{ids["help"]}">{t(w["help"])}</a><a href="{other}" hreflang="{"en" if lang == "de" else "de"}">{"English" if lang == "de" else "Deutsch"}</a><a class="btn small" href="{STORE}">App Store</a></nav></div></header>
  <main id="main">
    <div class="hero">
      <div class="wrap">
        <h1>{dot(t(META["h1"]))}</h1>
        <p class="lead">{t(META["lead"])}</p>
        <div class="actions"><a class="btn" href="{STORE}">{t(w["get"])}</a><a class="btn ghost" href="#{sid(SECTIONS[0])}">{t(w["see"])}</a></div>
        <p class="fine">{t(META["fine"])}</p>
      </div>
      <div class="stage">
        <p class="nowline" aria-hidden="true"><span data-now>{t(w["now"])}</span></p>
        <div class="wrap devices"><div class="screen">{img("mac-month", DEVICES["items"][1][3], lazy=False)}</div>{phone("iphone-month", ("Monat mit den Terminen des Tages darunter", "Month with the day's events underneath"), lazy=False)}</div>
      </div>
    </div>

    <section class="demo" aria-labelledby="demo-h"><div class="wrap">
      <h2 id="demo-h">{dot(t(DEMO["h2"]))}</h2>
      <p class="intro">{t(DEMO["p"])}</p>
      <div class="quick">
        <p class="quick-say"><span data-demo="say">{t(first[1])}</span><i class="caret"></i></p>
        <div class="quick-got" data-demo="got" data-color="{first[5]}"><span data-demo="kind">{t(first[2])}</span><b data-demo="title">{t(first[3])}</b><span data-demo="when">{t(first[4])}</span></div>
      </div>
      <div class="picks" role="group" aria-label="{t(DEMO["try"])}">{buttons}</div>
    </div></section>

    <div class="wrap"><ul class="tiles">{tiles}</ul></div>

    <nav class="toc" aria-label="{t(w["toc"])}"><div class="wrap">{"".join(f'<a href="#{i}">{name}</a>' for i, name in toc)}</div></nav>

{"".join(section(s) for s in SECTIONS)}
    <section id="{ids["devices"]}" class="part" aria-labelledby="{ids["devices"]}-h"><div class="wrap">
      <h2 id="{ids["devices"]}-h">{t(DEVICES["h2"])}</h2>
      <div class="gear">{devices}</div>
      {points(DEVICES["small"]).replace('class="points"', 'class="points cards"')}
      <h3 class="keys-h">{t(KEYS["h3"])}</h3>
      <dl class="keys">{keys}</dl>
      <p class="fine">{t(KEYS["note"])}</p>
    </div></section>
{section(PERSONAL)}
    <section id="{ids["privacy"]}" class="part private" aria-labelledby="{ids["privacy"]}-h"><div class="wrap"><div class="panel">
      <h2 id="{ids["privacy"]}-h">{t(PRIVACY["h2"])}</h2>
      <div><ul>{"".join(f"<li>{t(p)}</li>" for p in PRIVACY["points"])}</ul>
      <p>{t(PRIVACY["more"])}</p></div>
    </div></div></section>

    <section id="{ids["help"]}" class="part" aria-labelledby="{ids["help"]}-h"><div class="narrow">
      <h2 id="{ids["help"]}-h">{t(w["help"])}</h2>
      <div class="faq">{faq}</div>
      <p class="contact">{("Fragen, Fehler oder Ideen? Schreib an", "Questions, bugs or ideas? Write to")[n]} <a href="mailto:day@aiity.de?subject=Day">day@aiity.de</a>{(" und nenn am besten Gerät, iOS- oder macOS-Version und was genau passiert ist.", ". It helps to name your device, the iOS or macOS version and what exactly happened.")[n]}</p>
    </div></section>

    <div class="end"><img src="{base}images/icon.png" width="96" height="96" alt="" loading="lazy"><h2>{dot(t(w["cta"]))}</h2><a class="btn" href="{STORE}">{t(w["get"])}</a></div>
  </main>
  <footer class="foot"><div class="wrap"><p>Day · {("Teil von", "Part of")[n]} <a href="https://aiity.de">aiity</a></p><nav aria-label="{("Fußzeile", "Footer")[n]}"><a href="{STORE}">App Store</a><a href="{base}changelog/{"de/" if lang == "de" else ""}">{t(w["news"])}</a><a href="privacy.html">{t(w["privacy"])}</a><a href="https://aiity.de/impressum">{t(w["imprint"])}</a><a href="mailto:day@aiity.de">{t(w["contact"])}</a></nav></div></footer>
<script src="{base}home.js"></script>
</body>
</html>
'''


for lang, path in (("de", "index.html"), ("en", "en/index.html")):
    (ROOT / path).write_text(build(lang), encoding="utf-8")
    print(path)

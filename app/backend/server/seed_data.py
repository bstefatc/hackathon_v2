"""Literal demo data, taken from the prototype (index.html). Every hall, station and card is invented.
Times are the prototype's; seed.py shifts them relative to the `now` it is given."""
from datetime import date, datetime, timezone

DEMO_NOW = datetime(2026, 12, 14, 9, 0, tzinfo=timezone.utc)
DEMO_DATE = date(2026, 12, 14)

HALLS = [(1, "Electronics", "chip"), (2, "Woodcraft", "saw"), (3, "Textiles", "sew"),
         (4, "Books & Games", "book"), (5, "Assembly & Wrapping", "gift"), (6, "Repair & Refurbish", "gear")]

LANGUAGES = [("en", "English", 1), ("pl", "Polski", 2), ("uk", "Українська", 3), ("fr", "Français", 4)]

BOARDS = [("EL-01", "Controller"), ("EL-02", "Power"), ("EL-03", "Glowbot panel"), ("EL-04", "Radio module"),
          ("EL-05", "Sensor board"), ("EL-06", "Sound board"), ("WC-01", "Wooden train"),
          ("WC-02", "Doll's wardrobe"), ("TX-01", "Plush bear"), ("TX-02", "Scarf"), ("BG-01", "Pop-up book"),
          ("BG-02", "Board game"), ("AW-01", "Gift set"), ("RR-01", "Repaired toy")]

# Cards that keep the prototype's own codes: English title -> code.
NAMED_CODES = {"Solder the connector": "K-014", "Inspect the joints": "K-015", "Fit the terminal": "K-021"}
FIRST_FREE_CODE = 100

# (hall id, station, responsible role id or None, [(board code, [(en, pl, uk), ...]), ...]) in creation order.
STATIONS = [
    (1, "Board intake", "intake_technician", [
        ("EL-05", [("Check the packaging", "Kontrola opakowania", "Огляд упаковки"),
                   ("Match the batch", "Zgodność partii", "Звірка партії")]),
        ("EL-06", [("Check for damage", "Kontrola uszkodzeń", "Огляд на пошкодження"),
                   ("Label the tray", "Oznaczenie tacy", "Маркування лотка")])]),
    (1, "Component fitting", "setup_technician", [
        ("EL-03", [("Fit resistors", "Montaż rezystorów", "Встановлення резисторів"),
                   ("Fit capacitors", "Montaż kondensatorów", "Встановлення конденсаторів"),
                   ("Fit the chip", "Montaż układu", "Встановлення мікросхеми"),
                   ("Diode polarity", "Polaryzacja diod", "Полярність діодів")]),
        ("EL-05", [("Fit the connector", "Montaż złącza", "Встановлення роз'єму"),
                   ("Fix the heatsink", "Mocowanie radiatora", "Кріплення радіатора"),
                   ("Fit buttons", "Montaż przycisków", "Встановлення кнопок"),
                   ("Check after fitting", "Kontrola po montażu", "Огляд після монтажу")])]),
    (1, "Soldering", "setup_technician", [
        ("EL-01", [("Solder the connector", "Lutowanie złącza", "Паяння роз'єму"),
                   ("Inspect the joints", "Kontrola lutów", "Огляд пайки")]),
        ("EL-02", [("Fit the terminal", "Montaż zacisku", "Монтаж клеми")]),
        ("EL-03", [("Solder the LEDs", "Lutowanie diod LED", "Паяння світлодіодів"),
                   ("Solder the wires", "Lutowanie przewodów", "Паяння дротів"),
                   ("Clean the tip", "Czyszczenie grotu", "Чистка жала"),
                   ("Check before switch-on", "Kontrola przed włączeniem", "Перевірка перед увімкненням")])]),
    (1, "Flashing", "setup_technician", [
        ("EL-01", [("Flash the controller", "Programowanie kontrolera", "Прошивка контролера")]),
        ("EL-03", [("Connect the programmer", "Podłączenie programatora", "Підключення програматора"),
                   ("Pick the firmware version", "Wybór wersji", "Вибір версії прошивки"),
                   ("Check the checksum", "Suma kontrolna", "Перевірка контрольної суми"),
                   ("Mark the flashed board", "Oznaczenie płytki", "Маркування прошитої плати")])]),
    (1, "Module assembly", "shift_lead", [
        ("EL-03", [("Assemble the case", "Montaż obudowy", "Збірка корпусу"),
                   ("Connect the ribbon", "Podłączenie taśmy", "Підключення шлейфу"),
                   ("Fix with screws", "Przykręcenie", "Кріплення гвинтами")]),
        ("EL-06", [("Fit the battery", "Montaż baterii", "Встановлення батареї"),
                   ("Serial number label", "Naklejka numeru", "Наклейка серійного номера"),
                   ("Check the module", "Kontrola modułu", "Огляд модуля")])]),
    (1, "Calibration", "setup_technician", [
        ("EL-03", [("Panel brightness", "Jasność panelu", "Яскравість панелі"),
                   ("Check against the reference", "Sprawdzenie wzorcem", "Перевірка еталоном")]),
        ("EL-05", [("Zero the sensor", "Zerowanie czujnika", "Нуль датчика"),
                   ("Record the calibration", "Zapis kalibracji", "Запис калібрування")])]),
    (1, "Testing", "quality_technician", [
        ("EL-05", [("Power test", "Test zasilania", "Тест живлення"),
                   ("Button test", "Test przycisków", "Тест кнопок"),
                   ("Battery test", "Test baterii", "Тест батареї")]),
        ("EL-06", [("Light test", "Test światła", "Тест світла"),
                   ("Sound test", "Test dźwięku", "Тест звуку"),
                   ("Where rejects go", "Gdzie odkładać braki", "Куди нести брак")])]),
    (1, "Board repair", "repair_technician", [
        ("EL-04", [("Replace the radio module", "Wymiana modułu radiowego", "Заміна радіомодуля"),
                   ("Re-solder the antenna", "Lutowanie anteny", "Перепаювання антени"),
                   ("Link test", "Test łączności", "Тест зв'язку")]),
        ("EL-03", [("Replace an LED", "Wymiana diody", "Заміна світлодіода"),
                   ("Remove solder", "Usuwanie lutu", "Зняття припою")])]),
    (1, "Final check", "shift_lead", [
        ("EL-06", [("Visual check", "Kontrola wizualna", "Зовнішній огляд"),
                   ("Box it", "Pakowanie", "Пакування в коробку"),
                   ("Sign off the batch", "Podpis partii", "Підпис партії")])]),
    (2, "Cutting", "shift_lead", [
        ("WC-01", [("Mark the blank", "Trasowanie", "Розмітка заготовки")])]),
    (2, "Lathe", None, [
        ("WC-02", [("Guard check", "Osłona", "Захисний кожух"),
                   ("Change the cutter", "Wymiana noża", "Заміна різця")])]),
    (2, "Sanding", "setup_technician", [
        ("WC-01", [("Sandpaper grit", "Ziarnistość", "Зернистість паперу")])]),
    (3, "Fabric cutting", "shift_lead", [
        ("TX-01", [("Lay the patterns", "Układanie szablonów", "Розкладка лекал")])]),
    (3, "Sewing", "setup_technician", [
        ("TX-01", [("Thread the machine", "Nawlekanie", "Заправка нитки")]),
        ("TX-02", [("Edge seam", "Szew brzegowy", "Шов по краю")])]),
    (3, "Stuffing", None, [
        ("TX-01", [("How much filling", "Ile wypełnienia", "Скільки набивки")])]),
    (4, "Printing", "setup_technician", [
        ("BG-01", [("Load the paper", "Ładowanie papieru", "Заправка паперу")])]),
    (4, "Binding", "shift_lead", [
        ("BG-01", [("Guillotine safety", "Gilotyna: bezpieczeństwo", "Гільйотина: безпека")])]),
    (4, "Game packing", "shift_lead", [
        ("BG-02", [("Check the game is complete", "Kompletność gry", "Комплектність гри")])]),
    (5, "Set assembly", "shift_lead", [
        ("AW-01", [("What goes in the set", "Skład zestawu", "Склад набору")])]),
    (5, "Wrapping", "shift_lead", [
        ("AW-01", [("Shrink wrapper", "Folia termokurczliwa", "Термоплівка")])]),
    (5, "Ribbons and bows", None, [
        ("AW-01", [("Bow to the sample", "Kokarda według wzoru", "Бант за зразком")])]),
    (6, "Intake", "repair_technician", [
        ("RR-01", [("Describe the fault", "Opis usterki", "Опис несправності")])]),
    (6, "Repair", "repair_technician", [
        ("RR-01", [("Take the toy apart", "Demontaż", "Розбирання іграшки")])]),
    (6, "Check", "quality_technician", [
        ("RR-01", [("Check after repair", "Kontrola po naprawie", "Перевірка після ремонту")])]),
]

# Board intake also has a French reader (D-3); every station reads en, pl, uk.
# Positions per station in station order (D-88) and the worker language rule (D-79).
POSITION_COUNTS = [2, 4, 3, 2, 3, 2, 3, 2, 2, 2, 2, 2, 2, 3, 2, 2, 2, 2, 3, 4, 2, 2, 3, 2]
WORKER_LANGUAGES = ["pl", "uk", "en", "uk", "pl", "pl", "uk", "en", "pl", "uk", "uk"]
ELECTRONICS_POSITIONS = 23
EXTRA_WORKERS = [("pl", 1), ("fr", 1)]  # Board intake extras (languages)

CREATED_AT = "2026-09-20 10:00"

# (id, board, station, reason, created, [history times]) in the prototype's order.
REQUESTS_OPEN = [
    (1, "EL-01", "Soldering", "New controller revision: rev D, connector turned 90°.", "2026-12-10 08:30"),
    (5, "EL-01", "Flashing", "New controller revision: rev D, different programmer connector.", "2026-12-10 08:40"),
    (2, "EL-02", "Soldering", "Different power terminal from the supplier, fixed from the top.", "2026-12-12 14:10"),
    (3, "EL-04", "Board repair", "New radio module RM-2: different antenna and test point.", "2026-12-13 11:45"),
]
REQUEST_CLOSED = (4, "WC-01", "Cutting", "New saw blade, different guard.", "2026-11-17 08:00")

K014_REV2_STEPS = {
    "en": ["Check the board marking: rev D has two dots", "Check the connector orientation: key on the left",
           "Compare the result with the sample"],
    "pl": ["Sprawdź oznaczenie płytki: rev D ma dwie kropki", "Sprawdź orientację złącza: klucz po lewej",
           "Porównaj wynik ze wzorem"],
    "uk": ["Звір маркування плати: rev D має дві крапки", "Перевір орієнтацію роз'єму: ключ ліворуч",
           "Звір результат зі зразком"],
}

# (card title en, months back from now, text, handled)
NOTES = [
    ("Clean the tip", 1, "The tip at the station is not the one on the card any more. "
     "It was cleaned with the wrong sponge.", False),
    ("Where rejects go", 0, "The reject tray was moved. The card shows the old place, "
     "and a board nearly went in with the good ones.", False),
    ("Guard check", 1, "The guard closes differently from the card: you have to press until it clicks.", False),
    ("Mark the blank", 2, "The marking on the card is for the old blade. Noticed before cutting.", True),
]

HANDS = "A veteran shows this at the station. Call them."
PLACES, WORK, WRONG = "Places and materials", "How the work goes", "When something is wrong"

# (station, topic, question, answer or None, state, checked date) for hall 1, ids 1..26 in this order.
GUIDE = [
    ("Flashing", PLACES, "Where are the spare programmer cables?",
     "In the grey drawer under the programmer table, left section.", "printed", "2026-10-06"),
    ("Flashing", WRONG, "What do I do if the programmer does not see the board?",
     "Unplug the cable, wait five seconds and plug it in again. If that fails twice, call the hall's responsible.",
     "printed", "2026-10-14"),
    ("Flashing", WORK, "May I change the firmware version myself?",
     "No. The card at your workplace sets the version. If the screen shows another one, "
     "call the hall's responsible.", "printed", "2026-10-21"),
    ("Flashing", WRONG, "How can I tell the programmer contacts are worn?", HANDS, "printed", "2026-11-03"),
    ("Flashing", WRONG, "Where does a board that failed to flash go?",
     "Put it in the red «Retry» tray on the right. Do not flash it a second time yourself.",
     "closed", "2026-12-12"),
    ("Flashing", WORK, "Should the programmer be switched off during a break?", None, "open", None),
    ("Board intake", WORK, "How do I tell which revision a board is?",
     "Check the revision marking on the card at your workplace. The Hollow pages on revisions contradict each "
     "other, so do not go by them. If the board does not look like the card, set the tray aside and call the "
     "hall's responsible.", "printed", "2026-10-08"),
    ("Board intake", PLACES, "Who do I ask when the veteran is busy?",
     "Look in this binder first. If the answer is not here, go to the hall's responsible, not to the veteran.",
     "printed", "2026-10-08"),
    ("Board intake", WRONG, "What if a batch has boards of a different revision from the card?",
     "Do not accept the batch. Set the tray apart and call the hall's responsible. "
     "The veteran explains what a new revision means.", "closed", "2026-12-11"),
    ("Component fitting", PLACES, "Where do I get components when the tray is empty?",
     "From the «Components» rack at the end of the row; the boxes are labelled with the board code. "
     "Do not take them from the next station.", "printed", "2026-10-09"),
    ("Component fitting", WRONG, "What if a part does not match the card?",
     "Do not fit it. Put the board aside and call the hall's responsible.", "printed", "2026-10-20"),
    ("Component fitting", WORK, "I know the job, but not this hall. Where do I start?",
     "With the cards at your workplace and this binder, even if the work is familiar. Work next to the veteran "
     "on your first day: there are hot tools close by.", "closed", "2026-11-24"),
    ("Soldering", WORK, "When do I switch on the extractor?",
     "Before you switch on the iron. If you cannot hear the extractor pulling, do not solder and call the "
     "hall's responsible.", "printed", "2026-10-07"),
    ("Soldering", WORK, "Where does the iron go when I am not soldering?",
     "Only in its holder, even for a few seconds. Never leave it on the bench.", "printed", "2026-10-07"),
    ("Soldering", WRONG, "How do I change the board without touching the tip?", HANDS, "printed", "2026-10-13"),
    ("Soldering", WORK, "What temperature do I set on the iron?",
     "The one on the card at your workplace. Do not set it from memory or from old Hollow pages.",
     "closed", "2026-12-09"),
    ("Soldering", WRONG, "Where do I report a burn, or a burn that nearly happened?", None, "open", None),
    ("Module assembly", WRONG, "What do I do if a battery gets hot?",
     "Do not hold it and do not fit it into the module. Step back and call the hall's responsible. "
     "The veteran shows how to handle a hot battery.", "printed", "2026-10-23"),
    ("Module assembly", PLACES, "Where are the spare battery trays?", None, "open", None),
    ("Calibration", WORK, "May I calibrate from the Hollow page about the Glowbot test jig?",
     "No. The Hollow has hundreds of such pages, and the ones we opened were empty or out of date. "
     "Calibrate from the card at your workplace.", "printed", "2026-10-15"),
    ("Calibration", WRONG, "What if the reading does not match the reference?", HANDS, "closed", "2026-12-02"),
    ("Testing", WRONG, "How do I avoid a shock from the test lead?", HANDS, "printed", "2026-10-20"),
    ("Testing", WORK, "How do I log a reject in FORGE?", None, "open", None),
    ("Board repair", WORK, "Where do I keep my hands while the hot-air tool is on?", HANDS, "printed", "2026-10-09"),
    ("Board repair", WORK, "Where do I stand when I watch the veteran work?",
     "To the side, not over the board, an arm's length away. Keep your hands to yourself until the hot-air tool "
     "is back in its holder.", "printed", "2026-10-22"),
    ("Final check", WORK, "May I close a box without the Quality mark?",
     "No. Do not pack the batch without the quality technician's mark.", "printed", "2026-10-12"),
]

# Hall 1: (months back from now, new, repeat).
ASK_COUNTS = [(2, 14, 5), (1, 7, 16), (0, 2, 9)]

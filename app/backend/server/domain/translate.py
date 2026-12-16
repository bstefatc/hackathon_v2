"""Print-time translation (SG-12, D-71): the prototype's fixed English to Polish/Ukrainian table.
Any text not in the table, and every French text, reads "Translation to come." No outside call is made."""
from typing import Optional

HANDS = "A veteran shows this at the station. Call them."
HANDS_LINE = HANDS

_INDEX = {"pl": 0, "uk": 1}

TR: dict[str, tuple[str, str]] = {
    "Places and materials": ("Miejsca i materiały", "Місця й матеріали"),
    "How the work goes": ("Kolejność pracy", "Порядок роботи"),
    "When something is wrong": ("Gdy coś jest nie tak", "Коли щось не так"),
    HANDS: ("To pokazuje weteran przy stanowisku. Zawołaj go.", "Це показує ветеран біля станції. Покличте його."),
    "Where are the spare programmer cables?": ("Gdzie leżą zapasowe kable programatora?", "Де лежать запасні кабелі програматора?"),
    "In the grey drawer under the programmer table, left section.": ("W szarej szufladzie pod stołem programatora, lewa przegroda.", "У сірій шухляді під столом програматора, ліва секція."),
    "What do I do if the programmer does not see the board?": ("Co zrobić, gdy programator nie widzi płytki?", "Що робити, якщо програматор не бачить плату?"),
    "May I change the firmware version myself?": ("Czy mogę sam zmienić wersję oprogramowania?", "Чи можна самому змінити версію прошивки?"),
    "Unplug the cable, wait five seconds and plug it in again. If that fails twice, call the hall's responsible.": ("Odłącz kabel, odczekaj pięć sekund i podłącz ponownie. Jeśli dwa razy nie pomoże, zawołaj odpowiedzialnego hali.", "Від'єднай кабель, зачекай п'ять секунд і під'єднай знову. Не допомогло двічі — клич відповідального холу."),
    "No. The card at your workplace sets the version. If the screen shows another one, call the hall's responsible.": ("Nie. Wersję określa karta twojego stanowiska. Jeśli na ekranie jest inna, zawołaj odpowiedzialnego hali.", "Ні. Версію задає картка твого робочого місця. Якщо на екрані інша — клич відповідального холу."),
    "How can I tell the programmer contacts are worn?": ("Jak poznać, że styki programatora są zużyte?", "Як зрозуміти, що контакти програматора зношені?"),
    "Where does a board that failed to flash go?": ("Gdzie odłożyć płytkę, której nie udało się zaprogramować?", "Куди дівати плату, яка не прошилась?"),
    "Put it in the red «Retry» tray on the right. Do not flash it a second time yourself.": ("Połóż ją na czerwonej tacy «Retry» po prawej. Nie programuj jej drugi raz sam.", "Поклади в червоний лоток «Retry» праворуч. Вдруге сам не прошивай."),
    "Should the programmer be switched off during a break?": ("Czy trzeba wyłączać programator na przerwie?", "Чи треба вимикати програматор на перерві?"),
    "Where do I put the board after flashing?": ("Gdzie odłożyć płytkę po zaprogramowaniu?", "Куди класти плату після прошивки?"),
    "Put the flashed board in tray «F» to the right of the programmer.": ("Zaprogramowaną płytkę połóż na tacy «F» po prawej od programatora.", "Прошиту плату клади в лоток «F» праворуч від програматора."),
    "How do I tell which revision a board is?": ("Jak rozpoznać rewizję płytki?", "Як розпізнати ревізію плати?"),
    "Check the revision marking on the card at your workplace. The Hollow pages on revisions contradict each other, so do not go by them. If the board does not look like the card, set the tray aside and call the hall's responsible.": ("Oznaczenie rewizji sprawdź na karcie swojego stanowiska. Strony Hollow o rewizjach są ze sobą sprzeczne, nie kieruj się nimi. Jeśli płytka nie wygląda jak na karcie, odłóż tacę i zawołaj odpowiedzialnego hali.", "Маркування ревізії дивись на картці свого робочого місця. Сторінки Hollow про ревізії суперечать одна одній, за ними не звіряй. Плата не схожа на картку — відклади лоток і клич відповідального холу."),
    "Who do I ask when the veteran is busy?": ("Kogo pytać, gdy weteran jest zajęty?", "Кого питати, коли ветеран зайнятий?"),
    "Look in this binder first. If the answer is not here, go to the hall's responsible, not to the veteran.": ("Najpierw zajrzyj do tej teczki. Jeśli nie ma tu odpowiedzi, idź do odpowiedzialnego hali, nie do weterana.", "Спершу подивись у цю теку. Немає відповіді — йди до відповідального холу, не до ветерана."),
    "What if a batch has boards of a different revision from the card?": ("Co zrobić, gdy w partii są płytki innej rewizji niż na karcie?", "Що робити, якщо в партії плати іншої ревізії, ніж на картці?"),
    "Do not accept the batch. Set the tray apart and call the hall's responsible. The veteran explains what a new revision means.": ("Nie przyjmuj partii. Odłóż tacę osobno i zawołaj odpowiedzialnego hali. Co oznacza nowa rewizja, wyjaśnia weteran.", "Партію не приймай. Відклади лоток окремо і клич відповідального холу. Що означає нова ревізія, пояснює ветеран."),
    "Where do I get components when the tray is empty?": ("Skąd brać elementy, gdy taca jest pusta?", "Де брати компоненти, коли лоток порожній?"),
    "From the «Components» rack at the end of the row; the boxes are labelled with the board code. Do not take them from the next station.": ("Z regału «Components» na końcu rzędu; pudełka są podpisane kodem płytki. Nie bierz ich z sąsiedniego stanowiska.", "На стелажі «Components» в кінці ряду, коробки підписані кодом плати. З сусідньої станції не бери."),
    "What if a part does not match the card?": ("Co zrobić, gdy element nie zgadza się z kartą?", "Що робити, якщо деталь не збігається з карткою?"),
    "Do not fit it. Put the board aside and call the hall's responsible.": ("Nie montuj go. Odłóż płytkę na bok i zawołaj odpowiedzialnego hali.", "Не встановлюй її. Відклади плату вбік і клич відповідального холу."),
    "I know the job, but not this hall. Where do I start?": ("Znam tę pracę, ale nie tę halę. Od czego zacząć?", "Я знаю роботу, але не цей хол. З чого почати?"),
    "With the cards at your workplace and this binder, even if the work is familiar. Work next to the veteran on your first day: there are hot tools close by.": ("Od kart swojego stanowiska i tej teczki, nawet jeśli praca jest znajoma. Pierwszy dzień pracuj obok weterana: obok są gorące narzędzia.", "З карток свого робочого місця і цієї теки, навіть якщо робота знайома. Перший день працюй поруч із ветераном: тут поруч гарячий інструмент."),
    "When do I switch on the extractor?": ("Kiedy włączać wyciąg?", "Коли вмикати витяжку?"),
    "Before you switch on the iron. If you cannot hear the extractor pulling, do not solder and call the hall's responsible.": ("Zanim włączysz lutownicę. Jeśli nie słychać, że wyciąg ciągnie, nie lutuj i zawołaj odpowiedzialnego hali.", "До того, як вмикаєш паяльник. Не чути, що витяжка тягне, — не паяй і клич відповідального холу."),
    "Where does the iron go when I am not soldering?": ("Gdzie odkładać lutownicę, gdy nie lutuję?", "Куди класти паяльник, коли не паяєш?"),
    "Only in its holder, even for a few seconds. Never leave it on the bench.": ("Tylko do podstawki, nawet na kilka sekund. Nigdy nie zostawiaj jej na stole.", "Тільки в підставку, навіть на кілька секунд. На столі не лишай."),
    "How do I change the board without touching the tip?": ("Jak wymienić płytkę, nie dotykając grotu?", "Як міняти плату, щоб не торкнутися жала?"),
    "What temperature do I set on the iron?": ("Jaką temperaturę ustawić na lutownicy?", "Яку температуру ставити на паяльнику?"),
    "The one on the card at your workplace. Do not set it from memory or from old Hollow pages.": ("Tę z karty twojego stanowiska. Nie ustawiaj jej z pamięci ani według starych stron Hollow.", "Ту, що на картці твого робочого місця. Не став з пам'яті і не за старими сторінками Hollow."),
    "Where do I report a burn, or a burn that nearly happened?": ("Gdzie zgłosić oparzenie albo sytuację, w której prawie do niego doszło?", "Куди повідомляти про опік чи випадок, що мало не став опіком?"),
    "What do I do if a battery gets hot?": ("Co zrobić, gdy bateria się nagrzała?", "Що робити, якщо батарея нагрілася?"),
    "Do not hold it and do not fit it into the module. Step back and call the hall's responsible. The veteran shows how to handle a hot battery.": ("Nie trzymaj jej w ręce i nie wkładaj do modułu. Odsuń się i zawołaj odpowiedzialnego hali. Jak postępować z gorącą baterią, pokazuje weteran.", "Не тримай її в руці і не став у модуль. Відійди і клич відповідального холу. Як поводитися з гарячою батареєю, показує ветеран."),
    "Where are the spare battery trays?": ("Gdzie są zapasowe tace na baterie?", "Де лежать запасні лотки для батарей?"),
    "May I calibrate from the Hollow page about the Glowbot test jig?": ("Czy mogę kalibrować według strony Hollow o stanowisku testowym Glowbot?", "Чи можна калібрувати за сторінкою Hollow про тестовий стенд Glowbot?"),
    "No. The Hollow has hundreds of such pages, and the ones we opened were empty or out of date. Calibrate from the card at your workplace.": ("Nie. W Hollow są setki takich stron, a te, które otwieraliśmy, były puste albo nieaktualne. Kalibruj według karty swojego stanowiska.", "Ні. Таких сторінок у Hollow сотні, а ті, що ми відкривали, порожні або застарілі. Калібруй за карткою свого робочого місця."),
    "What if the reading does not match the reference?": ("Co zrobić, gdy odczyt nie zgadza się ze wzorcem?", "Що робити, якщо показ не сходиться з еталоном?"),
    "How do I avoid a shock from the test lead?": ("Jak uniknąć porażenia przewodem pomiarowym?", "Як не отримати удару від тестового щупа?"),
    "How do I log a reject in FORGE?": ("Jak zapisać brak w FORGE?", "Як записати брак у FORGE?"),
    "Where do I keep my hands while the hot-air tool is on?": ("Gdzie trzymać ręce, gdy działa lutownica na gorące powietrze?", "Як тримати руки, коли працює паяльний фен?"),
    "Where do I stand when I watch the veteran work?": ("Gdzie stać, gdy patrzę, jak pracuje weteran?", "Де стояти, коли дивлюся, як працює ветеран?"),
    "To the side, not over the board, an arm's length away. Keep your hands to yourself until the hot-air tool is back in its holder.": ("Z boku, nie nad płytką, na długość ręki. Trzymaj ręce przy sobie, dopóki narzędzie nie wróci do podstawki.", "Збоку, не над платою, на відстані витягнутої руки. Руки тримай при собі, поки фен не в підставці."),
    "May I close a box without the Quality mark?": ("Czy mogę zamknąć pudełko bez znaku jakości?", "Чи можна закрити коробку без відмітки якості?"),
    "No. Do not pack the batch without the quality technician's mark.": ("Nie. Bez znaku technika jakości nie pakuj partii.", "Ні. Без відмітки техніка якості партію не пакуй."),
}


def lookup(text: str, lang: str) -> Optional[str]:
    """The table's text for `lang`, or None (English, French and unknown texts have none)."""
    if lang not in _INDEX:
        return None
    key = text.strip()
    stripped = key[:-1] if key.endswith(".") else key
    row = TR.get(key) or TR.get(key + ".") or TR.get(stripped)
    return row[_INDEX[lang]] if row else None


TO_COME = "Translation to come."


def print_text(text: str, lang: str) -> tuple[str, bool]:
    """SG-12 (D-71): the table's text and True, or "Translation to come." and False. Never a copy of the English."""
    found = lookup(text, lang)
    return (found, True) if found else (TO_COME, False)

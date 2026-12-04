import json
TAGS = "#januarimwasser #vorsätze2027 #ziele #gewohnheiten #persönlichkeitsentwicklung #buchempfehlung"
APP = "📱 Als Bahn anlegen und abhaken: kostenlose App „Schwimmen – Begleiter zum Buch“"
BOOK = "📘 Mehr davon im Buch – Link in der Bio"

def check(n, nxt, date):
    return dict(id=f"b10-check{n}", when=date, type="post",
      slides=[dict(t="cover", kick=f"Wochen-Check {n}", h="Wer ist noch\n*im Wasser?*", sub=f"🏊 in die Kommentare.\nNächste Woche: {nxt}.")],
      alts=[f"Wochen-Check {n}: Wer ist noch im Wasser?"],
      caption=f"Wochen-Check {n} 🏊\n\nWer hat die Challenge diese Woche durchgezogen? Ein 🏊 in die Kommentare – und wenn’s nicht geklappt hat: einfach heute wieder rein. Schwimmen lernt man nicht in einer Woche.\n\nNächste Woche: {nxt}.\n\nEuer Michael\n\n{TAGS}")

def challenge(id_, date, kick, h, sub, cap):
    return dict(id=id_, when=date, type="reel", dur=3.4,
      slides=[dict(t="cover", kick=kick, h=h, sub=sub, fs=104), dict(t="cover", kick="Deine Challenge", h="Leg sie als\n*Bahn* an.", sub="In der kostenlosen App\n„Schwimmen – Begleiter zum Buch“", fs=104)],
      caption=cap)

P = [
 dict(id="b01-danke", when="2026-12-26T18:00:00+01:00", type="post",
  slides=[dict(t="cover", kick="24 Tage im Wasser", h="Ihr seid\n*geschwommen.*\nDanke.", sub="Die Verlosung läuft noch bis\n27.12., 23:59 Uhr.")],
  alts=["Ihr seid geschwommen. Danke. Verlosung bis 27.12."],
  caption="24 Tage. Mitten im Winter. Ihr seid jeden Tag ein Stück weiter ins Wasser gegangen – danke, dass ihr mitgeschwommen seid. 🌊\n\nNoch nicht bei der Verlosung dabei? Bis morgen, 27.12., 23:59 Uhr dein Lieblingstürchen unter den Post vom 24.12. schreiben. Wir verlosen drei signierte Bücher. Bedingungen: ertl-apps.de/verlosung\n\nUnd danach? Nicht raus aus dem Wasser. Am 1. Januar geht’s weiter. 🏊\n\nEuer Michael\n\n#24tageinswasser #danke #gewohnheiten #buchempfehlung #persönlichkeitsentwicklung"),
 dict(id="b02-gewinner", when="2026-12-28T18:00:00+01:00", type="post",
  slides=[dict(t="cover", kick="Verlosung", h="Die Gewinner\n*stehen fest.*", sub="Wir haben sie per Direktnachricht benachrichtigt. Danke an alle!")],
  alts=["Die Gewinner der Verlosung stehen fest"],
  caption="Die Gewinner der Verlosung stehen fest! 🎁\n\nDrei signierte Exemplare von „Schwimmen lernt man nicht beim Duschen“ gehen an drei von euch. Wir haben die Gewinner heute per Direktnachricht von @schwimmen.nicht.beim.duschen benachrichtigt – bitte nur auf Nachrichten von genau diesem Konto antworten.\n\nAlle anderen: Das Buch gibt’s im epubli-Shop, Link in der Bio.\n\nDanke fürs Mitmachen!\nEuer Michael\n\n#verlosung #24tageinswasser #buchempfehlung #gewohnheiten"),
 dict(id="b03-vorsatz-ziel", when="2026-12-29T18:00:00+01:00", type="post",
  slides=[
   dict(t="cover", kick="Neues Jahr", h="Vorsatz\noder *Ziel?*", sub="Der Unterschied passt in einen Satz.", foot="Wischen →"),
   dict(t="vs", h="Drei Beispiele", rows=[("Ich will gesünder leben.","Jeden Morgen 40 Liegestütze, vor dem Bad."),("Ich will mehr sparen.","Am 1. jedes Monats gehen 10 % automatisch weg."),("Mehr Zeit für die Familie.","Sonntags eine Stunde ohne Handy.")], top=130),
   dict(t="tip", h="Ein Ziel hat einen *Tag, eine Uhrzeit und eine Zahl.*", b="Ein Vorsatz hat nur ein Gefühl."),
   dict(t="tip", h="Schreib uns *deinen Vorsatz.*", b="Wir machen ein Ziel daraus – in den Kommentaren.", book=True)],
  alts=["Vorsatz oder Ziel?","Drei Beispiele: Vorsatz gegen Ziel","Ein Ziel hat einen Tag, eine Uhrzeit und eine Zahl","Schreib uns deinen Vorsatz – Buchcover"],
  caption="Draußen ist es kalt. Drinnen werden Vorsätze gefasst. 🌊\n\nVorsatz: „Ich will gesünder leben.“\nZiel: „Jeden Morgen 40 Liegestütze, noch vor dem Bad.“\n\nDer Unterschied? Ein Ziel hat einen Tag, eine Uhrzeit und eine Zahl. Ein Vorsatz hat nur ein Gefühl.\n\nWisch durch 👉 und schreib uns deinen Vorsatz – wir machen ein Ziel daraus.\n\nEuer Michael\n\n" + TAGS),
 dict(id="b04-mitmachen", when="2026-12-30T18:00:00+01:00", type="post",
  slides=[dict(t="cover", kick="Mitmachen", h="Schreib uns\ndeinen *Vorsatz.*", sub="Michael macht ein Ziel daraus.")],
  alts=["Schreib uns deinen Vorsatz – Michael macht ein Ziel daraus"],
  caption="Mitmach-Aktion zum Jahreswechsel ✍️\n\nSchreib deinen Vorsatz für 2027 in die Kommentare. Michael antwortet mit einem Ziel daraus – mit Tag, Uhrzeit und Zahl.\n\nBeispiel:\nVorsatz: „Ich will mehr lesen.“\nZiel: „Jeden Abend 10 Seiten, bevor das Handy ans Ladekabel kommt.“\n\n" + TAGS),
 dict(id="b05-silvester", when="2026-12-31T15:00:00+01:00", type="reel", dur=2.6,
  slides=[dict(t="cover", h="Dieses Jahr", fs=130, top=520, wave=1500), dict(t="cover", h="Dieses Jahr\nnicht *duschen.*", fs=130, top=520, wave=1350), dict(t="cover", h="Dieses Jahr\nnicht duschen.\n*Schwimmen.*", fs=130, top=520, wave=1150), dict(t="cover", kick="Frohes neues Jahr", h="Wir sehen uns\nam *1. Januar.*", sub="Januar im Wasser – 4 Wochen, 4 Themen.", fs=110, top=480, wave=1000)],
  caption="Dieses Jahr nicht duschen. Schwimmen. 🌊\n\nNicht über das Wasser nachdenken – reingehen. Wir sehen uns am 1. Januar: 4 Wochen „Januar im Wasser“.\n\nKommt gut rüber!\nEuer Michael & Philip\n\n#silvester #neuesjahr #vorsätze2027 #januarimwasser #buchempfehlung"),
 dict(id="b06-start", when="2027-01-01T12:00:00+01:00", type="post",
  slides=[
   dict(t="cover", kick="Januar im Wasser", h="Tag 1.\n*Kopf unter.*", sub="4 Wochen, 4 Themen aus dem Buch.", foot="Wischen →"),
   dict(t="steps", h="So geht’s", items=["Woche 1: Gesundheit","Woche 2: Geld","Woche 3: Miteinander","Woche 4: Du selbst"]),
   dict(t="tip", h="Jeden Mittwoch eine *Mini-Challenge.*", b="Jeden Samstag der Wochen-Check: Wer ist noch im Wasser?"),
   dict(t="tip", h="Leg dein Ziel als *Bahn* an.", b="In der kostenlosen App „Schwimmen – Begleiter zum Buch“ – mit Erinnerung.")],
  alts=["Januar im Wasser – Tag 1, Kopf unter","Woche 1 Gesundheit, Woche 2 Geld, Woche 3 Miteinander, Woche 4 Du selbst","Jeden Mittwoch eine Mini-Challenge","Ziel als Bahn in der App anlegen"],
  caption="🌊 Tag 1 · Kopf unter.\n\nIm Advent seid ihr Grad für Grad reingegangen. Jetzt seid ihr drin – und wir bleiben im Wasser.\n\nIm Januar: 4 Wochen, 4 Themen aus dem Buch. Gesundheit, Geld, Miteinander, du selbst. Jeden Mittwoch eine Mini-Challenge, jeden Samstag der Wochen-Check.\n\n👉 Kommentiere „Drin“, wenn du dabei bist.\n" + APP + "\n\nFrohes neues Jahr!\nEuer Michael\n\n" + TAGS),
 dict(id="b07-gesundheit", when="2027-01-04T18:00:00+01:00", type="post",
  slides=[
   dict(t="cover", kick="Woche 1 · Gesundheit", h="3 Gewohnheiten,\ndie *nichts kosten.*", foot="Wischen →"),
   dict(t="tip", num="01", h="Wasser zuerst", b="Ein großes Glas Wasser, bevor der Kaffee kommt. Deine Nieren filtern jeden Tag rund 180 Liter Blutflüssigkeit."),
   dict(t="tip", num="02", h="Liegestütze vor dem Bad", b="Zwei Quadratmeter Boden reichen. Unsere Regel: 40 Stück, noch vor dem Bad."),
   dict(t="tip", num="03", h="Die tiefe Hocke", b="Dreimal am Tag 30 Sekunden, Fersen am Boden. Die meisten verlieren sie zwischen Schulbeginn und 30.")],
  alts=["Woche 1 Gesundheit: 3 Gewohnheiten, die nichts kosten","01 Wasser zuerst","02 Liegestütze vor dem Bad","03 Die tiefe Hocke"],
  caption="Woche 1 · Gesundheit 💧\n\nDrei Gewohnheiten aus dem Buch, die keinen Cent kosten:\n\n1️⃣ Wasser zuerst – ein großes Glas, bevor der Kaffee kommt\n2️⃣ Liegestütze vor dem Bad – unsere Regel: 40 Stück\n3️⃣ Die tiefe Hocke – dreimal am Tag 30 Sekunden\n\nWelche nimmst du diese Woche mit? Schreib 1, 2 oder 3 in die Kommentare.\n\n" + BOOK + "\n" + APP + "\n\nEuer Michael\n\n" + TAGS),
 challenge("b08-ch-wasser", "2027-01-06T18:00:00+01:00", "Challenge · Woche 1", "Ein Glas Wasser,\n*bevor der Kaffee\nkommt.*", "7 Tage lang.",
  "✅ Challenge der Woche: Ein großes Glas Wasser, bevor der Kaffee kommt – 7 Tage lang.\n\nStell dir das Glas abends schon hin. Dann ist es morgens das Erste, was du siehst.\n\n👉 Kommentiere „Dabei“.\n" + APP + "\n\nEuer Michael\n\n" + TAGS),
 dict(id="b09-dranbleiben", when="2027-01-08T18:00:00+01:00", type="post",
  slides=[dict(t="cover", h="Mitte Januar\ngeben die meisten\nauf. *Du nicht.*", sub="Weil du ein Ziel hast statt eines Vorsatzes.", fs=100)],
  alts=["Mitte Januar geben die meisten auf. Du nicht."],
  caption="Mitte Januar geben die meisten ihre Vorsätze auf. Du nicht. 💪\n\nNicht, weil du mehr Willen hast. Sondern weil du ein Ziel hast statt eines Vorsatzes: einen Tag, eine Uhrzeit, eine Zahl.\n\nWer ist noch im Wasser? 🏊 in die Kommentare.\n\nEuer Michael\n\n#januarimwasser #dranbleiben #gewohnheiten #ziele #buchempfehlung"),
 check(1, "Geld", "2027-01-09T11:00:00+01:00"),
 dict(id="b11-geld", when="2027-01-11T18:00:00+01:00", type="post",
  slides=[
   dict(t="cover", kick="Woche 2 · Geld", h="3 Zahlen, die du\n*kennen solltest.*", foot="Wischen →"),
   dict(t="tip", num="01", h="Dein Stundenlohn", b="Was du zum Leben und Sparen brauchst, geteilt durch deine Arbeitsstunden. Beispiel aus dem Buch: 60.000 € ÷ 1.600 h = 37,50 €."),
   dict(t="tip", num="02", h="Deine Zahl", b="Das 25-Fache deiner Jahresausgaben. Bei 2.500 € im Monat sind das 750.000 € – die Vier-Prozent-Regel.", fine="Keine Anlageberatung."),
   dict(t="tip", num="03", h="Der Faktor 2", b="Verluste wiegen etwa doppelt so schwer wie Gewinne (Kahneman & Tversky). Wer das weiß, entscheidet ruhiger.")],
  alts=["Woche 2 Geld: 3 Zahlen, die du kennen solltest","01 Dein Stundenlohn","02 Deine Zahl – das 25-Fache der Jahresausgaben","03 Der Faktor 2"],
  caption="Woche 2 · Geld 💶\n\nDrei Zahlen aus dem Buch, die du kennen solltest:\n\n1️⃣ Dein Stundenlohn – was eine Stunde deiner Zeit wert ist\n2️⃣ Deine Zahl – das 25-Fache deiner Jahresausgaben\n3️⃣ Der Faktor 2 – Verluste wiegen etwa doppelt so schwer wie Gewinne\n\nKeine Anlageberatung – aber ein guter Anfang.\n\n" + BOOK + "\n\nEuer Michael\n\n" + TAGS),
 challenge("b12-ch-zahl", "2027-01-13T18:00:00+01:00", "Challenge · Woche 2", "Rechne deine\n*Zahl* aus.", "Monatsausgaben × 12 × 25.\nEin Zettel reicht.",
  "✅ Challenge der Woche: Rechne deine Zahl aus.\n\nMonatsausgaben × 12 × 25 = so viel bräuchtest du ungefähr, um nicht mehr arbeiten zu müssen (die Vier-Prozent-Regel aus dem Buch). Keine Anlageberatung – aber eine Zahl, die vieles klarer macht.\n\n👉 Kommentiere „Gerechnet“, wenn du’s gemacht hast. Die Zahl selbst bleibt natürlich bei dir.\n\nEuer Michael\n\n" + TAGS),
 check(2, "Miteinander", "2027-01-16T11:00:00+01:00"),
 dict(id="b14-miteinander", when="2027-01-18T18:00:00+01:00", type="post",
  slides=[
   dict(t="cover", kick="Woche 3 · Miteinander", h="3 Dinge, die\n*Beziehungen tragen.*", foot="Wischen →"),
   dict(t="tip", num="01", h="Zuhören, um zu verstehen", b="Zwischen Frage und Antwort vergeht im Schnitt eine Zehntelsekunde. Wir planen die Antwort, während der andere noch spricht."),
   dict(t="tip", num="02", h="Die 3S-Regel", b="Selbstverständlich. Sehr gerne. Sofort. Ein Ruf entsteht durch viele kleine gehaltene Zusagen."),
   dict(t="tip", num="03", h="Ungeteilte Zeit", b="Zwei Stunden ungeteilte Aufmerksamkeit schlagen zwei Wochen Urlaub. Kein Gerät, keine Nebenbeschäftigung.")],
  alts=["Woche 3 Miteinander: 3 Dinge, die Beziehungen tragen","01 Zuhören, um zu verstehen","02 Die 3S-Regel","03 Ungeteilte Zeit"],
  caption="Woche 3 · Miteinander 🤝\n\nDrei Dinge aus dem Buch, die Beziehungen tragen – privat wie im Job:\n\n1️⃣ Zuhören, um zu verstehen – nicht, um zu antworten\n2️⃣ Die 3S-Regel – selbstverständlich, sehr gerne, sofort\n3️⃣ Ungeteilte Zeit – kein Gerät, keine Nebenbeschäftigung\n\nMarkier jemanden, mit dem du diese Woche Zeit verbringen willst.\n\n" + BOOK + "\n\nEuer Michael\n\n" + TAGS),
 challenge("b15-ch-handy", "2027-01-20T18:00:00+01:00", "Challenge · Woche 3", "Eine Stunde\n*ohne Handy.*", "Mit einem Menschen, der dir\nwichtig ist. Diese Woche, einmal.",
  "✅ Challenge der Woche: Eine Stunde ohne Handy – mit einem Menschen, der dir wichtig ist.\n\nHandy in einen anderen Raum, nicht nur umdrehen. Eine Stunde reicht.\n\n👉 Kommentiere „Dabei“.\n" + APP + "\n\nEuer Michael\n\n" + TAGS),
 check(3, "Du selbst", "2027-01-23T11:00:00+01:00"),
 dict(id="b17-selbst", when="2027-01-25T18:00:00+01:00", type="post",
  slides=[
   dict(t="cover", kick="Woche 4 · Du selbst", h="Dich selbst\n*besser kennen.*", foot="Wischen →"),
   dict(t="tip", num="01", h="Das Fremdbild", b="Wir beurteilen uns nach unseren Absichten, andere nach unserem Verhalten. Frag: „Wofür würdest du mich um Rat fragen?“"),
   dict(t="tip", num="02", h="Der Wertekompass", b="Schreib 10 Dinge auf, die dir wichtig sind. Streich, bis 3 übrig sind. Was bleibt, entscheidet mit."),
   dict(t="tip", num="03", h="Dankbarkeit", b="Einmal pro Woche aufschreiben, wofür du dankbar bist. So lief die bekannte Studie dazu (Emmons & McCullough, 2003).")],
  alts=["Woche 4 Du selbst: Dich selbst besser kennen","01 Das Fremdbild","02 Der Wertekompass","03 Dankbarkeit"],
  caption="Woche 4 · Du selbst 🧭\n\nDie letzte Januar-Woche gehört dir:\n\n1️⃣ Das Fremdbild – frag jemanden: „Wofür würdest du mich um Rat fragen?“\n2️⃣ Der Wertekompass – 10 Dinge aufschreiben, streichen bis 3\n3️⃣ Dankbarkeit – einmal pro Woche aufschreiben\n\nWas davon probierst du zuerst?\n\n" + BOOK + "\n\nEuer Michael\n\n" + TAGS),
 challenge("b18-ch-werte", "2027-01-27T18:00:00+01:00", "Challenge · Woche 4", "10 Dinge.\n*Streich bis 3.*", "Dein Wertekompass für 2027.\n10 Minuten, ein Zettel.",
  "✅ Challenge der Woche: dein Wertekompass.\n\nSchreib 10 Dinge auf, die dir im Leben wichtig sind. Dann streich, bis nur 3 übrig sind. Der Reiz liegt nicht im Aufschreiben, sondern im Streichen.\n\n👉 Verrätst du uns eins deiner drei? Ab in die Kommentare.\n\nEuer Michael\n\n" + TAGS),
 dict(id="b19-rueckblick", when="2027-01-30T11:00:00+01:00", type="post",
  slides=[
   dict(t="cover", kick="Januar im Wasser", h="31 Tage im Wasser.\n*Was bleibt?*", foot="Wischen →"),
   dict(t="tip", h="*Bleib drin.*", b="Ein Ziel pro Monat reicht – mit Tag, Uhrzeit und Zahl. Lieber eins, das hält, als zehn, die nach drei Wochen weg sind."),
   dict(t="tip", h="Mehr davon\nim *Buch.*", b="„Schwimmen lernt man nicht beim Duschen“ – Link in der Bio.", book=True)],
  alts=["31 Tage im Wasser – was bleibt?","Bleib drin: ein Ziel pro Monat","Mehr davon im Buch – Buchcover"],
  caption="31 Tage im Wasser. Was bleibt? 🌊\n\nNicht jede Challenge wird zur Gewohnheit – muss sie auch nicht. Wenn du aus dem Januar ein einziges Ziel mitnimmst, das hält, hat es sich gelohnt.\n\nUnser Vorschlag für den Februar: ein Ziel pro Monat. Mit Tag, Uhrzeit und Zahl.\n\nDanke, dass ihr dabei wart!\n\n" + BOOK + "\n" + APP + "\n\nEuer Michael\n\n" + TAGS),
]
json.dump(P, open("kampagne.json", "w"), ensure_ascii=False, indent=1)
print(len(P), "posts")

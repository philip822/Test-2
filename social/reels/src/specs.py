# Reel specs: each scene has 'vo' (voice line). Voice per brand.
def END_T(vo, t2='Speichern\n*nicht vergessen.*', cta='Mehr in der App', t1='Tennis Season Coach', fine='Link in der Bio'):
    return dict(type='end', t1=t1, t2=t2, cta=cta, fine=fine, vo=vo, tr='zoom')

def UEDW(n, theme, name_hook, vo_hook, court, tip, mood='drive'):
    return dict(id=f'tsc-uedw{n:02d}', brand='tennis', theme=theme, mood=mood, deco='court' if theme in ('court', 'clay') else 'glow',
        scenes=[dict(type='hook', kick=f'Übung der Woche #{n}', text=name_hook, vo=vo_hook),
                dict(court, type='court', tr='left'),
                dict(tip, type='tip', tr='up'),
                END_T('Speicher dir die Übung!', t1=f'Übung der Woche #{n}')])

TENNIS = [
 dict(id='tsc-fahrplan', brand='tennis', theme='night', mood='drive', scenes=[
   dict(type='hook', kick='Sommersaison 2027', text='Von der Halle\nbis zum *ersten\nPunktspiel.*', vo='Von der Halle bis zum ersten Punktspiel.'),
   dict(type='tip', num='01', title='Januar–Februar:\n*Grundlagen.*', body='Technik, Beinarbeit, Aufschlag-Rhythmus.', vo='Januar und Februar: Grundlagen.', tr='left'),
   dict(type='tip', num='02', title='März:\n*spielnah.*', body='Zählen, Aufschlag + 1, Signature-Schlag.', vo='März: spielnah.', tr='left'),
   dict(type='tip', num='03', title='April:\n*Matchform.*', body='Matchsimulation und Doppel-Taktik.', vo='April: Matchform.', tr='left'),
   dict(type='phone', title='Und den *Plan?*', img='img/plantall.jpg', scroll=1900, vo='Und den Plan?'),
   END_T('Macht Tennis Season Coach.', t2='Macht\n*die App.*', cta='Link in der Bio', fine='Tennis Season Coach · App Store')]),
 UEDW(1, 'court', 'Cross, Cross,\n*Longline.*', 'Übung der Woche: Cross, Cross, Longline.',
   dict(title='2× cross, dann *longline.*', vo='Zweimal cross – dann der Wechsel longline. Wer longline spielt, darf danach ans Netz.',
     players={'A': dict(x=.72, y=1.03, l='A'), 'B': dict(x=.28, y=-.03, l='B', c='b')},
     events=[[0, .13, 'ball', 'A', [.3, .05], 'cross'], [.15, .13, 'ball', 'B', [.72, .96], 'cross'], [.3, .14, 'ball', 'A', [.82, .05], 'longline', 1],
             [.31, .2, 'move', 'B', [.8, -.03]], [.5, .13, 'ball', 'B', [.3, .96], 'cross'], [.5, .2, 'move', 'A', [.3, 1.03]],
             [.68, .13, 'ball', 'A', [.75, .05], 'cross'], [.84, .12, 'ball', 'B', [.2, .96], 'longline', 1]]),
   dict(title='Erst wechseln, wenn\nder *Ball gut kommt.*', body='Nicht jeder dritte Ball muss ein Gewinner sein.', vo='Aber nur, wenn der Ball gut kommt.')),
 UEDW(2, 'clay', 'König\n*des Platzes.*', 'Übung der Woche: König des Platzes.',
   dict(title='Wer punktet,\nwird *König.*', vo='Wer den Punkt gewinnt, wird König – und keiner steht rum.',
     players={'K': dict(x=.5, y=.02, l='K', c='b'), 'A': dict(x=.5, y=1.0, l='A'), 'B': dict(x=1.08, y=1.06, l='B'), 'T': dict(x=1.06, y=.58, l='T', c='t')},
     events=[[.02, .1, 'ball', 'T', [.5, .97], 'Zuspiel'], [.14, .12, 'ball', 'A', [.3, .05]], [.27, .12, 'ball', 'K', [.8, .95]], [.27, .12, 'move', 'A', [.78, 1.0]],
             [.4, .12, 'ball', 'A', [.12, .1], 'Punkt!', 1], [.42, .1, 'move', 'K', [.25, .05]], [.55, .14, 'text', [.5, .27], 'Neuer König!'],
             [.58, .18, 'move', 'A', [.5, .02]], [.58, .2, 'move', 'K', [1.08, 1.12]], [.6, .15, 'move', 'B', [.5, 1.0]], [.8, .1, 'ball', 'T', [.5, .97], 'Zuspiel']]),
   dict(title='Profi-Variante:\nNur der *Signature-\nSchlag* zählt.', body='Der König punktet nur mit seinem Signature-Schlag.', vo='Profi-Variante: Nur Punkte mit dem Signature-Schlag zählen.'), mood='bright'),
 UEDW(3, 'night', 'Aufschlag auf\n*Zielzonen.*', 'Übung der Woche: Aufschlag auf Zielzonen.',
   dict(title='Außen. Körper. *Mitte.*', vo='Drei Zonen: außen, Körper, Mitte. Sag vorher an, wohin der Aufschlag geht.',
     players={'S': dict(x=.56, y=1.03, l='S')}, zones=[[.13, .235, .11, .12, 0], [.255, .235, .11, .12, 0], [.38, .235, .11, .12, 0]],
     events=[[.05, .14, 'ball', 'S', [.18, .29], 'außen', 0, .6], [.35, .14, 'ball', 'S', [.31, .29], 'Körper', 0, .6], [.65, .14, 'ball', 'S', [.44, .29], 'Mitte', 1, .6],
             [.0, .05, 'pulse', 'S'], [.3, .05, 'pulse', 'S'], [.6, .05, 'pulse', 'S']]),
   dict(title='Gleicher *Ballwurf*\nfür alle drei.', body='Sonst liest der Gegner deinen Aufschlag.', vo='Wichtig: immer der gleiche Ballwurf.')),
 UEDW(4, 'light', 'Volley-Duell\n*am Netz.*', 'Übung der Woche: Volley-Duell am Netz.',
   dict(title='Volley auf Volley.\nDann: *Angriff.*', vo='Volley auf Volley, ganz nah am Netz. Nach zehn Kontakten darf einer angreifen.',
     players={'A': dict(x=.48, y=.34, l='A', c='b'), 'B': dict(x=.52, y=.66, l='B')},
     events=[[.03 + i * .075, .07, 'ball', 'A' if i % 2 == 0 else 'B', [.54, .64] if i % 2 == 0 else [.46, .36]] for i in range(8)] + [[.68, .1, 'ball', 'B', [.12, .12], 'Angriff!', 1]]),
   dict(title='Kurz und *vor dem Körper.*', body='Kein Ausholen – nur blocken.', vo='Kurze Bewegung, Ball vor dem Körper treffen.'), mood='bright'),
 UEDW(5, 'court', 'Return gegen den\n*2. Aufschlag.*', 'Übung der Woche: Return gegen den zweiten Aufschlag.',
   dict(title='Schritt vor.\n*Tief* returnieren.', vo='Einen Schritt nach vorn und früh treffen. Der Return geht tief auf die Rückhand.',
     players={'S': dict(x=.42, y=-.03, l='S', c='b'), 'R': dict(x=.66, y=1.05, l='R')},
     events=[[0, .15, 'move', 'R', [.64, .93]], [.02, .13, 'text', [.66, .82], 'Schritt vor'], [.2, .14, 'ball', 'S', [.6, .72], '2. Aufschlag', 0, .5],
             [.36, .13, 'ball', 'R', [.2, .06], 'Return tief', 1], [.38, .25, 'move', 'R', [.55, .68]], [.66, .22, 'text', [.55, .57], 'Punkt übernehmen']]),
   dict(title='Dann *vorrücken.*', body='Return auf die Rückhand – und den Punkt übernehmen.', vo='Und dann: vorrücken und den Punkt übernehmen.')),
 UEDW(6, 'clay', 'Split-Step\n*auf Signal.*', 'Übung der Woche: Split-Step auf Signal.',
   dict(title='Sprung. Signal. *Start.*', vo='Kleiner Sprung, dann zeigt der Trainer die Richtung. Und los – so schnell du kannst.',
     players={'A': dict(x=.3, y=.97, l='A'), 'B': dict(x=.5, y=.97, l='B'), 'C': dict(x=.7, y=.97, l='C'), 'T': dict(x=.5, y=.42, l='T', c='t')},
     events=[[.02, .12, 'text', [.5, .33], 'Split-Step!']] + [[.06, .06, 'pulse', p] for p in 'ABC'] +
            [[.2, .14, 'text', [.5, .33], '← links']] + [[.24, .16, 'move', p, [x - .16, .97]] for p, x in (('A', .3), ('B', .5), ('C', .7))] +
            [[.45, .06, 'pulse', p] for p in 'ABC'] + [[.52, .14, 'text', [.5, .33], 'rechts →']] + [[.56, .2, 'move', p, [x + .16, .97]] for p, x in (('A', .3), ('B', .5), ('C', .7))] +
            [[.8, .06, 'pulse', p] for p in 'ABC']),
   dict(title='Landen, wenn der\nGegner *trifft.*', body='Nicht vorher, nicht danach.', vo='Gelandet wird genau, wenn der Gegner den Ball trifft.'), mood='bright'),
 UEDW(7, 'night', 'Stopp\n*und Lob.*', 'Übung der Woche: Stopp und Lob.',
   dict(title='Stopp kurz.\nLob *drüber.*', vo='Einer spielt den Stopp. Der andere läuft vor und spielt den Lob drüber.',
     players={'A': dict(x=.5, y=.4, l='A', c='b'), 'B': dict(x=.5, y=.99, l='B')},
     events=[[.05, .13, 'ball', 'A', [.42, .6], 'Stopp', 0, .25], [.05, .22, 'move', 'B', [.44, .66]], [.3, .2, 'ball', 'B', [.55, .07], 'Lob', 1, 1.5],
             [.32, .25, 'move', 'A', [.55, .12]], [.62, .2, 'text', [.5, .3], 'Tausch!']]),
   dict(title='Gefühl\n*statt Kraft.*', body='Schläger öffnen, Ball abbremsen.', vo='Gefühl statt Kraft – Kinder lieben diese Übung.'), mood='bright'),
 UEDW(8, 'court', 'Doppel:\n*Poach auf Signal.*', 'Übung der Woche: Poach im Doppel.',
   dict(title='Offene Hand:\n*kreuzen.*', vo='Offene Hand heißt kreuzen, Faust heißt bleiben. Dein Partner weiß sofort Bescheid.',
     players={'S': dict(x=.72, y=1.03, l='S'), 'N': dict(x=.32, y=.64, l='N'), 'R': dict(x=.28, y=-.03, l='R', c='b'), 'P': dict(x=.7, y=.3, l='P', c='b')},
     events=[[.0, .12, 'text', [.32, .77], '✋ offen'], [.14, .13, 'ball', 'S', [.3, .06], 'Aufschlag'], [.29, .12, 'ball', 'R', [.62, .7], 'Return'],
             [.29, .12, 'move', 'N', [.58, .6]], [.42, .1, 'ball', 'N', [.64, .34], 'Poach!', 1], [.56, .2, 'text', [.5, .2], 'Punkt!']]),
   dict(title='Erst los, wenn der\nReturn *getroffen* ist.', body='Zu früh – und er spielt longline.', vo='Aber erst los, wenn der Return getroffen ist.')),
 UEDW(9, 'light', 'Aufschlag\n*plus eins.*', 'Übung der Woche: Aufschlag plus eins.',
   dict(title='Aufschlag – dann\n*sofort angreifen.*', vo='Aufschlag – und den nächsten Ball sofort mit der Vorhand angreifen. Lauf dafür um die Rückhand herum.',
     players={'S': dict(x=.55, y=1.03, l='S'), 'T': dict(x=.45, y=0, l='T', c='t')},
     events=[[.03, .13, 'ball', 'S', [.3, .27], 'Aufschlag', 0, .5], [.17, .12, 'move', 'S', [.62, .86]], [.18, .12, 'ball', 'T', [.52, .8], 'Mitte'],
             [.31, .12, 'ball', 'S', [.85, .06], 'Vorhand!', 1], [.55, .12, 'move', 'S', [.55, 1.03]], [.6, .13, 'ball', 'S', [.32, .27], 'Aufschlag', 0, .5],
             [.75, .12, 'ball', 'T', [.35, .82]], [.75, .12, 'move', 'S', [.38, .86]], [.88, .1, 'ball', 'S', [.15, .06], 'sichern']]),
   dict(title='Der *dritte Ball*\nentscheidet.', body='Viele Punkte sind nach drei Schlägen vorbei.', vo='Viele Punkte entscheidet der dritte Ball.')),
 dict(id='tsc-skillcheck', brand='tennis', theme='light', mood='bright', scenes=[
   dict(type='hook', kick='Fortschritt', text='Wirkt dein\nTraining *wirklich?*', vo='Wirkt dein Training wirklich?'),
   dict(type='steps', title='Der *Skill-Check*', items=['Gleiche Aufgaben', 'Alle 4–6 Wochen', 'Ergebnisse zeigen'], vo='Mach den Skill-Check: gleiche Aufgaben, alle vier bis sechs Wochen, Ergebnisse zeigen.', tr='left'),
   dict(type='phone', title='Im *Spielerprofil.*', img='img/lena5.jpg', scroll=120, vo='In Tennis Season Coach direkt im Spielerprofil.'),
   END_T('Link in der Bio.', t2='Fortschritt,\n*den man sieht.*', cta='Link in der Bio', fine='Tennis Season Coach · App Store')]),
 dict(id='tsc-gruppe', brand='tennis', theme='clay', mood='bright', deco='court', scenes=[
   dict(type='hook', kick='Gruppentraining', text='6 Kinder.\nEin Platz.\n*Keiner steht rum.*', vo='Sechs Kinder, ein Platz – und keiner steht rum.'),
   dict(type='steps', title='*3 Stationen*', items=['Trainer: *Korrektur*', 'Spielform: *mit Zählen*', 'Koordination: *Leiter & Hütchen*'], vo='Drei Stationen: Trainer, Spielform, Koordination.', tr='left'),
   dict(type='phone', title='Wechsel alle\n*6–8 Minuten.*', img='img/live0.jpg', scroll=0, vo='Alle sechs bis acht Minuten wechseln – der Timer läuft mit.'),
   END_T('Link in der Bio.', t2='Live-Training\n*mit Timer.*', cta='Link in der Bio', fine='Tennis Season Coach · App Store')]),
 dict(id='tsc-signature2', brand='tennis', theme='night', mood='drive', scenes=[
   dict(type='hook', kick='Signature-Schlag · Teil 2', text='Den Signature-Schlag\n*ins Match bringen.*', size=104, vo='Den Signature-Schlag ins Match bringen.'),
   dict(type='tip', num='01', title='Den Punkt\n*dahin bauen.*', body='Welcher Ball davor macht ihn möglich?', vo='Bau den Punkt dahin.', tr='left'),
   dict(type='tip', num='02', title='Punkte zählen\n*doppelt.*', body='In Spielformen – wenn sie mit dem Signature-Schlag fallen.', vo='Trainier ihn in Spielformen – solche Punkte zählen doppelt.', tr='left'),
   dict(type='tip', num='03', title='Ein Wort\n*reicht.*', body='„Vorhand!“ – im Match erinnern.', vo='Und im Match reicht ein Wort.', tr='left'),
   END_T('Was ist dein Signature-Schlag?', t2='Was ist *dein*\nSignature-Schlag?', cta='Ab in die Kommentare')]),
 dict(id='tsc-live', brand='tennis', theme='light', mood='drive', scenes=[
   dict(type='hook', kick='Live-Training', text='Nie mehr\n*auf die Uhr\nschauen.*', vo='Nie mehr auf die Uhr schauen.'),
   dict(type='phone', title='Der Timer\n*läuft mit.*', img='img/live0.jpg', scroll=0, vo='Im Live-Training läuft der Timer mit – Block für Block.'),
   dict(type='steps', title='So läuft\n*die Stunde*', items=['Plan öffnen', 'Timer läuft mit', 'Am Ende kurz notieren'], vo='Plan öffnen, trainieren, am Ende kurz notieren.', tr='left'),
   END_T('Mehr Zeit fürs Coachen.', t2='Mehr Zeit\n*fürs Coachen.*', cta='Link in der Bio', fine='Tennis Season Coach · App Store')]),
 dict(id='tsc-erstes-match', brand='tennis', theme='court', mood='bright', deco='court', scenes=[
   dict(type='hook', kick='Für Spieler', text='Dein erstes\n*Punktspiel.*', vo='Dein erstes Punktspiel der Saison? So bist du bereit.'),
   dict(type='tip', num='01', title='Am Tag davor', body='Tasche packen. *Früh schlafen.*', vo='Am Tag davor: Tasche packen, früh schlafen.', tr='left'),
   dict(type='tip', num='02', title='Beim Einspielen', body='Zum Schluss: *dein Signature-Schlag.*', vo='Beim Einspielen zum Schluss dein Signature-Schlag.', tr='left'),
   dict(type='tip', num='03', title='Im Match', body='Ruhig atmen. *Ein Plan reicht.*', vo='Und im Match: ruhig atmen. Ein Plan reicht.', tr='left'),
   END_T('Viel Erfolg!', t2='*Viel Erfolg!*', cta='Spieler-Rolle gratis', fine='Tennis Season Coach · Link in der Bio')]),
]

def END_B(vo, t2, cta='Link in der Bio', t1='', fine='Schwimmen lernt man nicht beim Duschen'):
    return dict(type='end', t1=t1, t2=t2, cta=cta, fine=fine, vo=vo, tr='zoom')

def CHECK(n, theme, topic, seed):
    return dict(id=f'b10-check{n}', brand='book', theme=theme, mood='warm', water=220, seed=seed, scenes=[
        dict(type='hook', kick=f'Wochen-Check {n}', text='Wer ist noch\n*im Wasser?*', vo='Wochen-Check! Wer ist noch im Wasser?'),
        dict(type='tip', title='Nicht geklappt?', body='Einfach *heute* wieder rein.', vo='Nicht geklappt? Einfach heute wieder rein.'),
        END_B(f'Nächste Woche: {topic}.', t2=f'Nächste Woche:\n*{topic}.*', cta='🏊 in die Kommentare')])

BOOK = [
 dict(id='b01-danke', brand='book', theme='deep', mood='warm', water=300, scenes=[
   dict(type='hook', kick='24 Tage im Wasser', text='Ihr seid\n*geschwommen.*', vo='Vierundzwanzig Tage, mitten im Winter. Ihr seid geschwommen.'),
   dict(type='hook', text='*Danke.*', size=210, top=700, vo='Danke.', tr='zoom'),
   dict(type='tip', title='Verlosung bis\n*27.12., 23:59.*', body='Lieblingstürchen unter den Post vom 24.12.', vo='Die Verlosung läuft noch bis morgen Abend.'),
   END_B('Und am ersten Januar geht es weiter.', t1='Am 1. Januar geht’s weiter.', t2='*Bleib im Wasser.*')]),
 dict(id='b03-vorsatz-ziel', brand='book', theme='dawn', mood='warm', water=160, deco='bubbles', scenes=[
   dict(type='hook', kick='Neues Jahr', text='Vorsatz\noder *Ziel?*', size=150, vo='Vorsatz oder Ziel?'),
   dict(type='vs', title='Der Unterschied', rows=[['Ich will gesünder leben.', 'Jeden Morgen *40 Liegestütze.*'], ['Ich will mehr sparen.', 'Am 1. gehen *10 %* weg.'], ['Mehr Zeit für die Familie.', 'Sonntags *1 Stunde* ohne Handy.']],
        vo='Ich will gesünder leben: ein Vorsatz. Jeden Morgen vierzig Liegestütze: ein Ziel.', tr='left'),
   dict(type='hook', text='Ein Ziel hat\n*Tag, Uhrzeit\nund Zahl.*', vo='Ein Ziel hat einen Tag, eine Uhrzeit und eine Zahl.'),
   END_B('Schreib uns deinen Vorsatz – wir machen ein Ziel daraus.', t2='Schreib uns\n*deinen Vorsatz.*', cta='In die Kommentare')]),
 dict(id='b05-silvester', brand='book', theme='ink', mood='party', deco='stars', scenes=[
   dict(type='hook', text='Dieses Jahr …', size=150, top=760, vo='Dieses Jahr …'),
   dict(type='hook', text='nicht *duschen.*', size=150, top=760, vo='nicht duschen.', tr='zoom'),
   dict(type='hook', text='*Schwimmen.*', size=160, top=740, vo='Schwimmen.', tr='zoom', style='pop'),
   END_B('Frohes neues Jahr. Wir sehen uns am ersten Januar.', t1='Frohes neues Jahr!', t2='Wir sehen uns\nam *1. Januar.*', cta='Januar im Wasser', fine='Michael & Philip')]),
 dict(id='b06-start', brand='book', theme='deep', mood='deep', water=330, scenes=[
   dict(type='hook', kick='Januar im Wasser', text='Tag 1.\n*Kopf unter.*', size=150, vo='Tag eins. Kopf unter.'),
   dict(type='steps', title='4 Wochen,\n*4 Themen*', items=['Gesundheit', 'Geld', 'Miteinander', 'Du selbst'], vo='Vier Wochen, vier Themen: Gesundheit, Geld, Miteinander – und du selbst.', tr='left'),
   dict(type='tip', title='Jeden Mittwoch eine\n*Mini-Challenge.*', body='Samstags der Wochen-Check.', vo='Jeden Mittwoch eine Mini-Challenge.'),
   END_B('Bist du dabei? Kommentiere: Drin.', t2='Kommentiere\n*„Drin“.*', cta='Bist du dabei?')]),
 dict(id='b08-ch-wasser', brand='book', theme='dawn', mood='warm', water=200, scenes=[
   dict(type='hook', kick='Challenge · Woche 1', text='Ein Glas Wasser,\n*bevor der Kaffee\nkommt.*', size=110, vo='Challenge der Woche: ein Glas Wasser, bevor der Kaffee kommt.'),
   dict(type='stat', value=7, unit=' Tage', label='lang. *Jeden Morgen.*', vo='Sieben Tage lang.', tr='zoom'),
   dict(type='tip', title='Stell das Glas\n*abends schon hin.*', body='Dann ist es morgens das Erste, was du siehst.', vo='Tipp: Stell das Glas abends schon hin.'),
   END_B('Dabei? Schreib es in die Kommentare.', t2='Kommentiere\n*„Dabei“.*', cta='Bist du dabei?')]),
 dict(id='b09-dranbleiben', brand='book', theme='sunset', mood='deep', water=180, scenes=[
   dict(type='hook', text='Mitte Januar\ngeben die meisten\nauf.', size=112, vo='Mitte Januar geben die meisten auf.'),
   dict(type='hook', text='*Du nicht.*', size=210, top=700, vo='Du nicht.', tr='zoom', style='pop'),
   dict(type='tip', title='Weil du ein\n*Ziel* hast.', body='Tag, Uhrzeit, Zahl – *kein Gefühl.*', vo='Weil du ein Ziel hast. Keinen Vorsatz.'),
   END_B('Wer ist noch im Wasser?', t2='Wer ist noch\n*im Wasser?*', cta='🏊 in die Kommentare')]),
 CHECK(1, 'deep', 'Geld', 11),
 dict(id='b12-ch-zahl', brand='book', theme='ink', mood='deep', deco='none', scenes=[
   dict(type='hook', kick='Challenge · Woche 2', text='Rechne deine\n*Zahl* aus.', size=140, vo='Challenge der Woche: Rechne deine Zahl aus.'),
   dict(type='stat', value=2500, unit=' €', label='Ausgaben im Monat\n*× 12 × 25*', vo='Monatsausgaben, mal zwölf, mal fünfundzwanzig.', tr='left'),
   dict(type='stat', value=750000, unit=' €', label='= *deine Zahl.*', fine='Vier-Prozent-Regel aus dem Buch. Keine Anlageberatung.', vo='Bei zweitausendfünfhundert Euro sind das siebenhundertfünfzigtausend.', tr='zoom'),
   END_B('Die Zahl bleibt natürlich bei dir.', t2='Kommentiere\n*„Gerechnet“.*', cta='Die Zahl bleibt bei dir')]),
 CHECK(2, 'dawn', 'Miteinander', 13),
 dict(id='b15-ch-handy', brand='book', theme='sunset', mood='warm', water=160, scenes=[
   dict(type='hook', kick='Challenge · Woche 3', text='Eine Stunde\n*ohne Handy.*', size=140, vo='Challenge der Woche: eine Stunde ohne Handy.'),
   dict(type='tip', title='Mit einem Menschen,\nder dir *wichtig* ist.', body='Diese Woche, einmal.', vo='Mit einem Menschen, der dir wichtig ist.'),
   dict(type='tip', title='Handy in einen\n*anderen Raum.*', body='Nicht nur umdrehen.', vo='Und das Handy? In einen anderen Raum.', tr='left'),
   END_B('Bist du dabei?', t2='Kommentiere\n*„Dabei“.*', cta='Bist du dabei?')]),
 CHECK(3, 'deep', 'Du selbst', 17),
 dict(id='b18-ch-werte', brand='book', theme='dawn', mood='warm', water=180, scenes=[
   dict(type='hook', kick='Challenge · Woche 4', text='10 Dinge.\n*Streich bis 3.*', size=140, vo='Challenge der Woche: zehn Dinge aufschreiben – und streichen, bis drei übrig sind.'),
   dict(type='stat', value=10, label='Dinge, die dir\n*wichtig* sind.', vo='Zehn Dinge, die dir wichtig sind.', tr='zoom'),
   dict(type='stat', value=3, label='bleiben.\n*Die entscheiden mit.*', vo='Drei bleiben. Die entscheiden mit.', tr='zoom'),
   END_B('Verrätst du uns eins?', t2='Verrätst du uns\n*eins deiner drei?*', cta='In die Kommentare')]),
 dict(id='b19-rueckblick', brand='book', theme='deep', mood='deep', water=300, scenes=[
   dict(type='hook', kick='Januar im Wasser', text='31 Tage im Wasser.\n*Was bleibt?*', size=110, vo='Einunddreißig Tage im Wasser. Was bleibt?'),
   dict(type='tip', title='Ein Ziel\n*pro Monat.*', body='Mit Tag, Uhrzeit und Zahl.', vo='Ein Ziel pro Monat. Mit Tag, Uhrzeit und Zahl.'),
   dict(type='book', title='Mehr davon\n*im Buch.*', sub='Schwimmen lernt man nicht beim Duschen', vo='Mehr davon im Buch.'),
   END_B('Danke, dass ihr dabei wart. Bleib drin.', t1='Danke, dass ihr dabei wart.', t2='*Bleib drin.*')]),
]
ALL = {s['id']: s for s in TENNIS + BOOK}

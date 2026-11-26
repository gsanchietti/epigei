# Doubts about the official answer key

These are questions from `domande2026.pdf` where the official answer looks wrong or contradicts another question.
None of them has been changed: the app uses the official key from the grids on pages 44–46.

Keep in mind that the real exam is graded with the official key. A student who answers "correctly" against the key loses the point.
So for each doubt there are two ways to fix it:

- **keep the key and add a note** in the app explaining that the official answer is debatable, or
- **ask the Regione Marche** whether the key has a printing error.

Each entry shows the question, its options, the official answer (★) and why it is doubtful.
The doubts are ordered from the strongest to the weakest. They come from contradictions between questions, not from outside sources.

The answer key itself matches the PDF: all 523 letters were checked against the rendered grid pages.

---

## 1. Cc10: "all Cantharellus are yellow"

**Cc10.** Le specie fungine che appartengono al genere Cantharellus:

- A) sono tutte gialle ★
- B) comprendono alcune specie molto velenose
- C) sono tutte commercializzabili

**Why it's doubtful:** the PDF itself names grey and black Cantharellus.

- **Cr1** (answer A): Craterellus cornucopioides is "simile ai Cantharellus bruno-nerastri".
- **Cc5** names Cantharellus cinereus (grey-black) and Cantharellus melanoxeros (blackening).
- **Cc2** (answer C) says Cantharellus "sono tutti commercializzabili", which is exactly option C here.

**Likely cause:** a printing error in the grid, with C intended. The nearby Cc answers are coherent, so it's not a shifted row.

## 2. Mg9: "morels are very hard to confuse" (safety-relevant)

**Mg9.** Le Morchelle si possono confondere:

- A) molto difficilmente con altri funghi ★
- B) molto facilmente con i Boleti
- C) con i funghi lamellati

**Why it's doubtful:** other questions say the opposite.

- **C1** (answer A): "Le Morchelle si possono confondere con la Gyromitra esculenta".
- **B66** (answer A): Gyromitra "possono essere confusi con Morchelle".

Gyromitra esculenta is deadly (list 2a). Teaching that morels are "very hard to confuse" is the dangerous direction.
Among the three options, A is the only one that isn't plainly false. The doubt is about the wording, not the letter.

## 3. Be13 vs Be25: edulis boletes and gilled species

**Be13.** I Boleti del gruppo dell'edulis si possono confondere:

- A) solo con altre Boletaceae ★
- B) in taluni casi con le Morchelle
- C) anche con specie di conformazione analoga ma che hanno le lamelle

**Be25.** Nei primi stadi di sviluppo i Boleti del gruppo edulis:

- A) hanno l'anello
- B) possono essere confusi anche con specie lamellate ★
- C) risultano disgustosi

**Why it's doubtful:** Be13 says "only with other Boletaceae". Be25 says young ones can be confused with gilled species too. That is close to option C of Be13.
A student who learns Be25 is likely to answer C on Be13.

## 4. D20, D24, D25 vs D23: confiscation

**D23.** Coloro che nella raccolta non osservino le norme della legge regionale 18/2022 sono soggetti:

- A) alla confisca dei funghi raccolti
- B) a sanzioni amministrative
- C) alla confisca dei funghi raccolti e a sanzioni amministrative ★

**D20** (no licence), **D24** (wrong picking method) and **D25** (picking bans and limits, art. 8) all have option A "si procede alla confisca dei funghi raccolti". In each, the official answer is B, the fine amount.

**Why it's doubtful:** D23 says breaking the law means confiscation and a fine. In D20, D24 and D25 confiscation is offered as a wrong answer.
It's more an "only the most specific answer counts" problem than a real contradiction. Check the fine amounts and the confiscation rule against L.R. Marche 18/2022, art. 8 and the penalties article.

## 5. Mp4 and Mp18 vs Mp8 and C9: is Macrolepiota procera easy to confuse?

**Mp4.** La Macrolepiota procera: B) "è difficilmente confondibile per via della taglia" ★

**Mp18.** La Macrolepiota procera si può confondere: C) "difficilmente con altre specie per via della taglia" ★

**Mp8.** Macrolepiota procera si può confondere con: A) "le altre Macrolepiota" ★

**C9.** La Macrolepiota mastoidea può essere scambiata con: A) "Lepiota clypeolaria" ★

**Why it's doubtful:** two questions say it's hard to confuse; Mp8 says it is confused with other Macrolepiota.
The tension is mild: a big adult specimen is distinctive, but young or small ones are not. Small Lepiota species include deadly ones (list 2a).

## 6. Lg3: Leccinum "never have white flesh"

**Lg3.** I Leccinum e Leccinellum:

- A) sono funghi misteriosi
- B) tranne un'eccezione non hanno mai la carne bianca ★
- C) hanno dei larghi pori sul cappello

**Why it's doubtful:** in most Leccinum the flesh is whitish when cut and then darkens. So "never white flesh" is questionable.
B is still the only reasonable option. **Lg12** consistently marks "hanno sempre la carne bianca" as wrong.

## 7. Be6: boletes with unchanging white flesh

**Be6.** Le boletacee a carne bianca immutabile:

- A) sono rappresentate dai Boletus del gruppo "edulis" ★
- B) sono tutte commestibili
- C) possono comprendere anche specie non commestibili

**Why it's doubtful:** C is also defensible. Tylopilus felleus has white flesh that doesn't change colour and is not edible (bitter). **Be9** names it as the main look-alike of the edulis group.

## 8. A33: is colour useful for recognition?

**A33.** Il colore dei funghi:

- A) è molto importante per il riconoscimento
- B) non è molto significativo per il riconoscimento ★
- C) è dovuto alla clorofilla contenuta

**Why it's doubtful:** many other questions are answered by a "tipico colore" (cap, gills, milk, flesh turning colour).
It's minor: the intended meaning is probably "colour alone is not enough".

---

## Not a doubt, but worth knowing

- **B9 and E1** are almost the same question ("Nelle Marche…" / "Nella Regione Marche…"), with the same answer C.
  Because the wording differs, the exam picker doesn't treat them as duplicates, so both can show up in one simulated exam. Fix: treat them as one in `uniqueQuestions` / `pickExamQuestions` in `site/app.js`.
- **Group D legal figures** (fines, 3 kg limit, 3 cm minimum size, art. 841 c.c., d.p.r. 376/1995 art. 11) were checked only for consistency between questions, not against the text of L.R. Marche 18/2022.

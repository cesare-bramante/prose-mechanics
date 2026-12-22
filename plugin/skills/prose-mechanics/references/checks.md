# Checks (step 4)

The same checks as the optional regex checker in the GitHub repository, written to be applied by reading. Go through the text once per table that applies. Severity: **fix** = error against the cited norm, correct it; **review** = read in context, keep it if it is right there. Tags point to `SOURCES.md`.

Before checking, set aside what must not be touched: URLs, emails, inline code, placeholders (in braces, printf-style specifiers, dollar-sign variables), HTML tags. A hit inside a quotation or an example of the form itself is a mention: keep it.

## All languages

| ID | Sev. | Look for | Tags |
|---|---|---|---|
| double-space | fix | two or more spaces between words | |
| ellipsis | fix | four or more dots in a row: use exactly three or `…` | IT1 EN1 |
| space-before-punct | fix | a space before a comma, full stop, semicolon, colon, exclamation mark or question mark (not in French) | IT1 ES13 RO1 |
| dash-density | review | em dash, spaced en dash or double hyphen: short copy (store, UI, social, email) none; long text at most 1–2. Not in Spanish (raya) | AI3 HZ NS |

## Italian (it)

| ID | Sev. | Look for → write | Tags |
|---|---|---|---|
| gl-elision | fix | gl', degl', agl', dagl', negl', sugl' before a vowel → gli allievi, degli anni | IT16 IT26 |
| lo-gli-uno | review | il, i, un before s + consonant, z, gn, ps, pn, x → lo studio, gli zii, uno psicologo | IT23 IT16 |
| da-elision | review | d' before a, e, o, u: da never elides; di elides mostly before i- | IT18 IT26 |
| E-apostrophe | fix | E' → È | IT8 |
| e-apostrophe-lower | fix | e' used as the verb → è | IT8 |
| acute-accent | fix | words ending in -chè, -trè → perché, poiché, ventitré | IT2 IT25 |
| final-o-acute | fix | a word ending in -ó → -ò | IT25 |
| acute-a-i-u | review | a word ending in á, í, ú → à, ì, ù (some publishers allow í, ú; foreign words are fine) | IT25 |
| caps-apostrophe | fix | a capitalised word ending in an apostrophe (CITTA') → CITTÀ; PO', DA', FA', STA', VA', DI' are fine | IT8 IT25 |
| grave-e | fix | é, cioé, caffé, té, piè as words → è, cioè, caffè, tè | IT25 |
| wrong-accent | fix | quà, quì, sù, stò, fù, fà, stà, và → the same word without the accent; the imperatives take an apostrophe (fa', sta', va') | IT25 |
| missing-accent | fix | perche, poiche, affinche, benche, giacche, finche, nonche, anziche, piu, puo, gia, citta, universita, liberta, virtu, lunedi … venerdi → accented form | IT3 |
| ne-correlative | review | ne … ne meaning neither … nor → né … né | IT25 |
| ne-se-accent | fix | nè, sè → né, sé | IT2 IT3 |
| po | fix | pò → po' | IT2 |
| qual-e | fix | qual'è → qual è | IT9 |
| pero-tuttavia | fix | però tuttavia, bensì invece → keep one | IT5 |
| ed-euphonic | review | ed before a word not starting with e | IT6 |
| ad-euphonic | review | ad before a word not starting with a (ad esempio, ad hoc are fine) | IT6 |
| colon-capital | review | capital after a colon, unless direct speech, a quotation or a proper noun | IT11 |

## English (en)

| ID | Sev. | Look for → write | Tags |
|---|---|---|---|
| its-own | fix | it's own → its own | EN1 |
| a-an-vowel | review | a before a, e, i → an (a one, a union are fine) | EN6 EN8 |
| an-consonant | review | an before a consonant → a (an hour, an honor are fine) | EN6 EN8 |
| abbr-plural-apostrophe | review | ABBR's as a plural → MEPs; keep if possessive | EN1 |
| modal-of | fix | should / could / would / must / might of → have | |
| alot | fix | alot → a lot | |

## Spanish (es)

| ID | Sev. | Look for → write | Tags |
|---|---|---|---|
| monosyllable-tilde | fix | fué, fuí, dió, vió, guión, truhán, ión, fié, huí → no tilde (fue, dio, vio, guion) | ES22 ES23 |
| o-between-figures | fix | ó between figures → 3 o 4 | ES24 |
| el-stressed-a | fix | la / una before agua, águila, aula, alma, arma, área, hacha, habla, hambre, hada, acta, ave, ala, ancla, asa, arpa, asma → el agua, un águila | ES19 ES21 |
| acute-as-apostrophe | fix | ´ used inside a word as an apostrophe | ES17 |
| apostrophe-decimal | fix | apostrophe as a decimal separator (3'5) → comma or point | ES18 |
| contraction | fix | a el, de el → al, del (El as a proper name: keep) | ES3 ES4 |
| y-before-i | fix | y before a word starting with the sound /i/ (i-, hi- not followed by a vowel) → e | ES1 ES16 |
| o-before-o | fix | o before o-, ho- or 8 → u | ES2 |
| solo-accent | review | sólo, éste, ése, aquél and their forms → no accent unless there is real ambiguity | ES5 ES6 |
| thousands-point | review | 1.000-style thousands in running text → space (RAE); keep if formatted by the app (CLDR es-ES) | ES11 LOC1 |
| inverted-mark | fix | a sentence ending in ? or ! without ¿ or ¡ since the previous sentence end | ES9 |

## French (fr)

| ID | Sev. | Look for → write | Tags |
|---|---|---|---|
| t-euphonic | fix | -t'il, -t'elle, -t'on → a-t-il | FR13 FR14 |
| si-il | fix | si il, si ils → s'il, s'ils | FR11 |
| ma-ta-sa-vowel | review | ma, ta, sa before a vowel → mon amie | FR12 |
| elision-missing | review | je, me, te, se, ne, que, de, le, la, jusque before a vowel → elide (not before oui, onze, huit) | FR11 FR12 |
| contraction | review | à le, à les, de le, de les → au, aux, du, des, unless le / les is a pronoun | |
| A-capital | review | capital A as a preposition at a sentence start → À | FR4 |

Spacing, by variant (no-break space or narrow no-break space):

| ID | Sev. | fr-FR | fr-CA (OQLF) | Tags |
|---|---|---|---|---|
| nbsp-before / space-before | fix | no-break (thin) space before a semicolon, exclamation mark, question mark and closing guillemet | no space before a semicolon, exclamation mark or question mark (a thin space is allowed) | FR3 FR1 FR2 |
| nbsp-colon | fix | no-break space before a colon (not between digits) | same | FR3 FR1 FR2 |
| nbsp-after | fix | no-break space after an opening guillemet | same | FR3 FR1 |
| nbsp-guillemet | fix | (covered above) | no-break space before a closing guillemet | FR1 |
| nbsp-percent | fix | no-break space before the percent sign | same | FR1 |

## Romanian (ro)

| ID | Sev. | Look for → write | Tags |
|---|---|---|---|
| cedilla | fix | ş ţ Ş Ţ → ș ț Ș Ț (comma below) | RO1 |
| sint | fix | sînt, sint, sîntem, sînteți → sunt, suntem, sunteți | RO2 |
| old-i-inside | review | î inside a word → â (prefixed words such as neînțeles, reîncepe keep î) | RO1 RO2 |
| a-circ-initial | fix | â at the start of a word → î | RO1 |
| insa-commas | review | ", însă," inside a clause is not set off by commas | RO3 |
| decat-affirmative | review | decât meaning "only" with no negation (nu, nici, niciodată, n-) in the 40 characters before → doar / numai | RO6 |

## AI patterns (skip in use 2)

All **review**, case-insensitive. Numbers refer to `ai-patterns.md`.

- **ai-vocabulary (15)**: count the words from the table in `ai-patterns.md`, plus for English: leverage, utilize, facilitate, empower, streamline, cutting-edge, game-changer, realm, beacon, multifaceted, paramount, transformative, elevate, embark, supercharge, harness, unlock, unleash, seamless, holistic, synergy, ever-evolving, world-class, best-in-class, quietly. Report density per 1000 words in the closing line.
- **ai-parallelism (1)**: not just / not only / merely … but; it's not … it's · non solo … ma anche; non è …, è · no solo … sino también / sino que; no es …, es · non seulement … mais aussi / également; ce n'est pas … c'est · nu doar / numai … ci și; nu e …, e.
- **ai-runup (3)**: let's dive in, here's the thing, picture this, imagine a world, in today's (fast-paced) world, plot twist, the truth is · ecco il punto, immagina, nel mondo di oggi, scopriamo insieme, la verità è che · imagina, en el mundo actual, descubramos, la verdad es que · imaginez, dans le monde d'aujourd'hui, découvrons, la vérité c'est que · imaginează-ți, în lumea de azi, hai să descoperim, adevărul este că.
- **ai-metadiscourse (7)**: it's worth noting / important to note, the key point is, as you can see, in other words · è importante notare, vale la pena sottolineare, come si può vedere, in altre parole · cabe destacar, vale la pena señalar, como se puede ver, en otras palabras · il est important de noter, il convient de souligner, en d'autres termes · este important de menționat, merită subliniat, după cum se vede, cu alte cuvinte.
- **ai-ending (9)**: in conclusion, in summary, ultimately, overall, the future looks bright, at the end of the day · in conclusione, in sintesi, in definitiva, il futuro è luminoso · en conclusión, en resumen, en definitiva · en conclusion, en résumé, en définitive · în concluzie, pe scurt, în final.
- **ai-no-one (6)**: to be clear, don't get me wrong, I'm not saying · per essere chiari, non fraintendermi, non sto dicendo che · para que quede claro, no me malinterpretes · soyons clairs, comprenez-moi bien · ca să fie clar, nu mă înțelege greșit.
- **ai-announce (22)**: thrilled / excited / humbled / honored / delighted to announce or share · entusiasti / felici / orgogliosi / lieti di annunciare · nos complace anunciar, estamos encantados de presentar · ravis / fiers / heureux d'annoncer · încântați / mândri / bucuroși să anunțăm.
- **ai-filler (24)**: in terms of, in order to, with that in mind, that said, move the needle, low-hanging fruit, reach out, feel free to, hope this finds you well, circling back · non esitare a contattarci, sentiti libero di, a 360 gradi, un vero e proprio, al fine di, in un'ottica di, detto questo · no dudes en contactarnos, con el fin de, dicho esto · n'hésitez pas à nous contacter, afin de, cela dit · nu ezita să ne contactezi, în vederea, acestea fiind spuse.
- **ai-copula (21)**: serves as, stands as, functions as, boasts a · funge da, si configura come, si pone come, vanta un · funge como, se erige como, se posiciona como · fait office de, se positionne comme, s'impose comme · servește drept, se constituie în, se impune ca.
- **ai-knowledge-limit (29)**: as of my last update, not widely documented, based on available information · in base alle informazioni disponibili, non è documentato · según la información disponible · selon les informations disponibles · pe baza informațiilor disponibile.
- **ai-chat**: certainly!, of course!, great question!, you're absolutely right, I hope this helps, let me know, would you like, here is a · certo!, ottima domanda, spero sia utile, fammi sapere · ¡claro!, ¡excelente pregunta, espero que te sirva · bien sûr !, excellente question · sigur!, întrebare excelentă, sper că te ajută.
- **unicode-styled-letters (fix)**: bold- or italic-looking letters made with mathematical symbols instead of formatting: screen readers and search cannot read them; use plain text.
- **Format**: list items opening with a bold label and colon; emoji at the start of a heading or list item; markdown `**bold**` left in plain text; generic headings (Conclusion, Overview, Key takeaways, Next steps, Panoramica, Prossimi passi, Introduzione…); word. by. word. emphasis.

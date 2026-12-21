# prose-mechanics

A Claude skill, packaged as a plugin, for the last pass on text in five Latin-script languages: Italian, English, Spanish, French, Romanian.

## What it is for

Text written with an AI assistant has two kinds of problems. The first is style: the same handful of moves (contrast reframes, triads, "plays a key role", a dash in every sentence) that make readers stop trusting the text. The second is form: accents, apostrophes, commas and quotation marks that follow English habits instead of the rules of the language.

This skill fixes both before the text goes out: store listings, web pages, emails, UI strings, documents. It follows the official norm of each language and cites it, so every change can be checked. It does not touch the facts.

### Example

Italian store copy (invented for this example), before:

> Non è solo un'app per gli eventi: è un vero e proprio ecosistema per la tua cerchia. Perchè organizzare un'uscita non deve essere complicato — con orbiTome è semplice, veloce e intuitivo. In un mondo sempre più connesso, gioca un ruolo chiave nel creare legami autentici.

After use 1:

> orbiTome è un'app per organizzare uscite con la tua cerchia, in modo semplice e veloce.

What changed: contrast reframe, inflated "ecosistema", triad, the opener "In un mondo sempre più connesso" and the "ruolo chiave" claim removed (AI patterns); the dash removed (short copy); "perchè" would have become "perché" [IT2]. No feature was added: the text says only what the draft said.

## How to use

Ask Claude to review a text ("proofread", "correggi", "revisa", "corrige", "corectează"). When the request does not say what to do, it opens with a short menu in all five languages and offers four uses:

| Use | What you get |
|---|---|
| 1. Fix everything | AI patterns removed, then punctuation, grammar and typography fixed; the text plus a list of changes |
| 2. Punctuation and grammar only | The form fixed, wording and style untouched |
| 3. Analysis only | Each problem with the quoted line and the fix, no rewrite |
| 4. Set up preferences | A ready-to-paste line for Claude's instructions in your language, so the main rules also apply to ordinary chat replies, where the skill does not load |

Every use runs under the same guardrails: never invent a fact, never change tense, claim strength or who did what. The work is done in two passes:

1. AI patterns. It removes 31 patterns that make text read as machine-written, ranked as strong (act on one sighting) or weak alone: contrast reframes, staged openers, recap endings, metadiscourse, forced triads, inflated significance, AI vocabulary, announcement inflation, filler, bold labels, generic headings, chatbot residue and more. Sources: Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and its French counterpart, plus ideas adapted from [Humanizer](https://github.com/blader/humanizer), Slop Stopper and [no-ai-slop](https://github.com/petergyang/no-ai-slop). Italian, Spanish and Romanian equivalents are labelled adaptations.
2. Mechanics. It fixes punctuation, accents, elision and apostrophes, conjunctions, prepositions, homophones, typography and number formats, checked against the official norms of each language.

## Sources

Every rule cites an ID listed in [SOURCES.md](plugin/skills/prose-mechanics/SOURCES.md), linking the page it was checked against:

| Language | Main references |
|---|---|
| Italian | Accademia della Crusca (Consulenza linguistica), Treccani, EU Interinstitutional Style Guide |
| Spanish | RAE: *Diccionario panhispánico de dudas*, *Ortografía*, *Libro de estilo de la Justicia*, *Diccionario de la lengua española* |
| French | Académie française, Office québécois de la langue française (fr-CA), Microsoft Typography (fr-FR spacing) |
| Romanian | Academia Română: DOOM3, *Îndreptar ortografic, ortoepic și de punctuație*, 1993 decision on â and sunt |
| English | European Commission DGT English Style Guide, *Chicago Manual of Style*, Merriam-Webster |
| Numbers | Unicode CLDR locale data |

Rules the norms leave open (for example a comma before Italian "e", or "ma però") are marked as choices, not errors. House rules are labelled as house rules.

## How it works

- `SKILL.md`: workflow and the rules shared by all languages.
- `references/menu.md`: the start menu in five languages.
- `references/preferences.md`: the always-on instruction line in five languages (use 4).
- `references/guardrails.md`: integrity rules, applied before everything else.
- `references/ai-patterns.md`: pass A.
- `references/<lang>.md`: pass B, one file per language. Claude reads only the file it needs.
- `references/checks.md`: the mechanical and AI-pattern checks as a sourced checklist that Claude applies by reading. The plugin itself contains no code.

The skill lives in `plugin/skills/prose-mechanics/`. Outside the plugin, for local use and CI:

- `tools/check_mechanics.py`: the same checks as regexes, run without model tokens. URLs, code, placeholders (`{name}`, `%s`, `${x}`) and HTML tags are masked first. Each finding is `fix` (against the cited norm) or `review` (style signals, homophones, AI patterns, locale-dependent cases) and shows its source IDs. It also reports AI-vocabulary density per 1000 words.

```bash
python3 tools/check_mechanics.py --lang fr listing.txt
python3 tools/check_mechanics.py --lang fr --variant fr-CA listing.txt
python3 tools/check_mechanics.py --lang it --no-ai ui_strings.txt
python3 tools/check_mechanics.py --lang it --short store_listing.txt   # no dashes in short copy
```

## Design decisions

### Not adopted from the sources

Curly quotes as an AI sign (Wikipedia, humanizer): they are the norm in edited Italian, Spanish and French. A total ban on dashes (humanizer): it conflicts with the Spanish *raya* and with correct Italian and Romanian asides, so the skill limits dashes by length of copy instead. Cutting all hedges (Slop Stopper): real uncertainty stays; only stacked qualifiers go.

### Token budget

The skill reads only what a use needs: about 2,600 words for "fix everything", 1,300 for "punctuation and grammar only". The menu and the preferences lines load only when shown.

### Why no style presets

Journalistic, formal or casual presets have no shared official source, cannot be tested by regex, and push toward a generic voice. Channel profiles (UI, store, web, email, document) are the planned alternative.

## Other AI assistants

`prompts/portable-prompt.md` holds the same method as a single system prompt for assistants that cannot load skill files (custom GPTs, Gemini Gems, other projects), plus a short always-on version.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

Each rule has at least one case that must fire and one correct text that must not.

## Install

### Claude Code

```
/plugin marketplace add cesare-bramante/prose-mechanics
/plugin install prose-mechanics@prose-mechanics
```

### Claude apps (claude.ai, desktop)

Zip the `plugin/skills/prose-mechanics` folder and upload it as a custom skill.

## Limits

- Pattern checks cannot detect homophones, comma splices or most comma placement; the skill tells Claude to check those by reading.
- Wikipedia's patterns are observations, not proof of AI authorship. The skill uses them to improve writing, not to detect it.
- The current Romanian punctuation handbook (ÎOOP, 6th ed., 2024) is not freely online; the rules cite the 5th edition. The fr-FR reference (Imprimerie nationale) is not online either; the rules cite equivalent published fr-FR practice.

## Contributing

Another Latin-script language is welcome: add `references/<code>.md` with a source for each rule, add the sources to `plugin/skills/prose-mechanics/SOURCES.md`, add its rules to `references/checks.md` and to `RULES` in `tools/check_mechanics.py`, and add test cases.

---

### In italiano

#### A cosa serve

I testi scritti con un assistente AI hanno due tipi di problemi. Il primo è lo stile: le stesse mosse ripetute (contrapposizioni, terne di aggettivi, "gioca un ruolo chiave", trattini ovunque) che fanno perdere fiducia a chi legge. Il secondo è la forma: accenti, apostrofi, virgole e virgolette che seguono le abitudini dell'inglese invece delle regole della lingua. Questa skill corregge entrambi prima che il testo esca (schede store, pagine web, email, stringhe dell'interfaccia, documenti), seguendo le norme ufficiali di ogni lingua e citandole, senza toccare i fatti.

#### Come si usa

Si chiede a Claude di rivedere un testo ("correggi", "rivedi la punteggiatura", "analizza"). Se la richiesta non dice cosa fare, la skill mostra un menu in cinque lingue con quattro usi:

| Uso | Cosa ottieni |
|---|---|
| 1. Correggi tutto | Pattern AI tolti, poi punteggiatura, grammatica e tipografia corrette; il testo e l'elenco delle modifiche |
| 2. Solo punteggiatura e grammatica | La forma corretta, parole e stile come sono |
| 3. Solo analisi | Ogni problema con la riga citata e la correzione, senza riscrivere |
| 4. Imposta le preferenze | Una riga da incollare nelle istruzioni di Claude, così le regole principali valgono anche nelle risposte normali in chat, dove la skill non si carica |

#### Cosa non fa

Non inventa fatti, numeri, nomi o funzioni; non cambia il tempo verbale, la forza di un'affermazione o chi ha fatto cosa; non tocca segnaposto, codice, URL e valori formattati dall'app. Non serve a stabilire se un testo è stato scritto da un'AI.

#### Come controlla

Claude applica una lista di controlli con fonte (`references/checks.md`) e segnala ogni errore come `fix` (contro una norma citata) o `review` (da valutare nel contesto). Gli stessi controlli esistono come script in `tools/`, fuori dal plugin, per l'uso locale. Omofoni, virgole e frasi giustapposte li controlla Claude leggendo. Ogni regola rimanda alla sua fonte in `plugin/skills/prose-mechanics/SOURCES.md`.

#### Crediti

Autore: Cesare Bramante. Idee sui pattern da Humanizer (Siqi Chen), no-ai-slop (Peter Yang) e Slop Stopper (Caroline Cadwell); pattern di Wikipedia (WikiProject AI Cleanup); regole verificate sulle pagine di Crusca, Treccani, RAE, Académie française, OQLF, Academia Română e dexonline, DGT della Commissione europea; dati locali da Unicode CLDR e Babel. Scritta con l'aiuto di Claude (Anthropic). Elenco completo e licenze in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Credits

Author: Cesare Bramante ([cesare-bramante](https://github.com/cesare-bramante)).

- Pattern ideas from [Humanizer](https://github.com/blader/humanizer) by Siqi Chen, [no-ai-slop](https://github.com/petergyang/no-ai-slop) by Peter Yang and [Slop Stopper](https://github.com/killclickie/happyinternet) by Caroline Cadwell, all paraphrased.
- The editors of [WikiProject AI Cleanup](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup) and of the French Wikipedia help page on AI-generated text.
- The language institutions whose public pages every rule is checked against: Accademia della Crusca, Treccani, Real Academia Española, Académie française, Office québécois de la langue française, Academia Română and dexonline, the EU Directorate-General for Translation.
- Unicode CLDR and the Babel library for locale data.
- Written with the help of Claude (Anthropic).

Full list and licences: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## License

MIT for the code and rule text in this repository.

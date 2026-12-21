---
name: prose-mechanics
description: Final review of text in Italian, English, Spanish, French or Romanian. Removes AI-writing patterns without inventing facts, then fixes punctuation, accents, conjunctions, prepositions, homophones and typography against official norms (Crusca, RAE, Académie française/OQLF, DOOM3, EU and Chicago style guides), with a sourced checklist of mechanical checks. Use on text to publish or send (store listings, web pages, emails, UI strings, documents), to audit a draft without rewriting, or to set an always-on punctuation line in Claude's instructions. Triggers include "correggi", "rivedi", "punteggiatura", "proofread", "fix punctuation", "corrige", "revisa", "corectează", "de-slop", "sounds like AI". Not for code, and not needed for ordinary chat replies.
---

# Prose mechanics (IT / EN / ES / FR / RO)

## Start: choose the use
If the request does not say which use is wanted, show the block in `references/menu.md` exactly as written and wait. Skip the menu when the request is explicit (fix, correggi, solo punteggiatura, only grammar, analizza, detect, audit, preferenze, preferences), when the skill runs inside another task, or when no one can answer (then use 1 and say so). Reply in the user's language.

| Use | What to do |
|---|---|
| 1. Fix everything (default) | Pass A + Pass B; return the text and "What changed" |
| 2. Punctuation and grammar only | Pass B only, wording untouched; checks without the AI section |
| 3. Analysis only | Pass A + B findings: quoted line + fix in a few words; no rewrite, no score, no guess about AI authorship [NS] |
| 4. Set up preferences | Read `references/preferences.md` and stop there |

## Rules and their order
1. `references/guardrails.md` (always, first).
2. The user's own style guide or instructions.
3. `references/<lang>.md`: read only the language in use.
4. `references/ai-patterns.md` (Pass A; skip in use 2).

Rule tags like `[IT6]` point to `SOURCES.md` in this folder. Untagged rules are house rules. Do not apply rules that are not in these files; if a case is not covered, say so in one line.

## Workflow
1. Read the whole text. Note language and variant (it-IT, en-US / en-GB / EU, es-ES / es-MX, fr-FR / fr-CA, ro-RO), channel, reader and the voice traits to keep.
2. Pass A: mark patterns strongest first, then rewrite each point naturally instead of patching phrases [HZ].
3. Pass B: apply the language file and the common rules below.
4. Apply `references/checks.md`: the common table, the table for the language, and the AI section (not in use 2). Short copy = store, UI, social, email. Fix every `fix`; read every `review` in context. A finding inside a quotation or an example of the form itself is a mention: keep it. If the user also has the optional regex checker from the GitHub repository, its results can be used as a cross-check.
5. Manual pass: the homophones in the language file, comma splices, synonym cycling, the portability test.
6. Check against the guardrails (nothing added or lost), then run the checks again on the changed lines.
7. Deliver per the use table, plus a to-verify list if needed and one closing line per language: `it: 0 fix · 2 review kept · AI words 3.1/1000`. For text inside a chat reply, apply the rules without the report.

## Never change
Placeholders (in braces such as `{name}` and `{0}`, printf-style specifiers, numbered or braced dollar-sign variables), ICU syntax, HTML or Markdown tags, URLs, emails, code, product names and trademarks, intentional emoji, English terms kept on purpose, and values formatted at run time by the app's locale (CLDR) [LOC1].

## Common rules (all languages)
- No comma between subject and verb or verb and direct object [IT1 ES13 FR9 RO3].
- Restrictive relative clauses take no commas; non-restrictive ones do [IT1 RO3 EN3].
- A subordinate clause before the main clause is normally followed by a comma [IT1 EN1 RO3].
- Ellipsis: exactly three dots or `…` [IT1 IT12].
- Capitals keep their accents: È, À, É [IT8 FR4].
- One quotation-mark convention and one number format per text.
- Register (tu/Lei, tú/usted, tu/vous, tu/dumneavoastră) as the project already uses it (house rule).

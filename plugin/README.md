# prose-mechanics

A skill for the last pass on text in Italian, English, Spanish, French and Romanian, before it is published or sent: store listings, web pages, emails, UI strings, documents.

## What it does

- **Pass A, AI patterns**: removes 31 patterns that make text read as machine-written (contrast reframes, staged openers, recap endings, metadiscourse, forced triads, inflated vocabulary, filler, chatbot residue and more), without inventing or dropping facts.
- **Pass B, mechanics**: fixes punctuation, accents, elision and apostrophes, conjunctions, prepositions, homophones, typography and number formats, checked against the official norms of each language (Accademia della Crusca, Treccani, RAE, Académie française, OQLF, Academia Română, EU and Chicago style guides). Every rule cites its source.

Four uses: fix everything; punctuation and grammar only; analysis only; a ready-to-paste preferences line so the main rules also apply in ordinary chat replies.

## Install

Claude Code:

```
/plugin install prose-mechanics --marketplace cesare-bramante/prose-mechanics
```

## Try it

- "Correggi questa scheda store prima della pubblicazione"
- "Proofread this email, punctuation and grammar only"
- "Analizza questo testo: cosa suona scritto da un'AI?"
- "Revisa la puntuación de estas cadenas de la interfaz"

## What it runs and sends

Nothing. The plugin contains only instructions and reference documents: no scripts, hooks, MCP servers or network calls. The checks are applied by Claude by reading, from a sourced checklist. An optional regex script with tests is in the GitHub repository, outside the plugin. See the [privacy policy](PRIVACY.md).

## License

MIT © 2026 Cesare Bramante. Third-party credits in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Source and issues: https://github.com/cesare-bramante/prose-mechanics

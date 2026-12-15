# Use 4: preferences line

Give the user the line for each language they write in, inside a code block so it can be copied as is. Then say, in the user's language:
- where to paste it: Claude's personal preferences (Settings, "Instructions for Claude"; on mobile, Profile), which apply to every chat including projects, or a single project's instructions;
- that it applies only to chats started after the change;
- that it reduces errors but is not a check: for text that must be right, ask for use 1, 2 or 3.

Each line is checked with `scripts/check_mechanics.py` in its own language with `--short`: 0 findings. Re-run the check after editing a line.

## Italiano

```
PUNTEGGIATURA (sempre, anche nelle risposte): niente lineetta lunga come pausa; È maiuscola con l'accento, mai con l'apostrofo; accento acuto su perché, né, sé, grave su è, più, può; qual è senza apostrofo; po' con l'apostrofo; minuscola dopo i due punti; una sola convenzione di virgolette per testo. Testi da pubblicare → usa la skill prose-mechanics.
```

## English

```
PUNCTUATION (always, in replies too): no em dash as a pause; one spelling variant per text (US or UK); serial comma in US English, none by default in UK and EU English; no comma splices; check its / it's, your / you're, then / than. Text to be published → use the prose-mechanics skill.
```

## Español

```
PUNTUACIÓN (siempre, también en las respuestas): signos de apertura ¿ y ¡ siempre; comillas « » en primer lugar; punto y coma después de las comillas de cierre; solo y los demostrativos sin tilde; y pasa a e ante i- o hi-, o pasa a u ante o- u ho-; millares con espacio, nunca con punto. Textos para publicar → usa la skill prose-mechanics.
```

## Français

```
PONCTUATION (toujours, y compris dans les réponses) : espace insécable avant le deux-points et à l'intérieur des guillemets français ; espace fine insécable avant le point-virgule, le point d'exclamation et le point d'interrogation en fr-FR, aucune espace en fr-CA ; majuscules accentuées ; pas de tiret cadratin comme pause. Textes à publier → utilisez la skill prose-mechanics.
```

## Română

```
PUNCTUAȚIE (mereu, și în răspunsuri): ș și ț cu virgulă dedesubt, niciodată cu sedilă; â în interiorul cuvântului, î la început și la sfârșit; sunt, suntem; ghilimele „ ”; virgulă înainte de dar, iar, ci; fără virgulă înainte de și copulativ; fără linie de pauză ca simplă pauză. Texte de publicat → folosește skill-ul prose-mechanics.
```

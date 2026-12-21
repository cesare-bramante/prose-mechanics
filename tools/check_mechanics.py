#!/usr/bin/env python3
"""Mechanical and AI-pattern checks for Latin-script prose: it, en, es, fr, ro.

Usage:
    python3 check_mechanics.py --lang it file.txt
    python3 check_mechanics.py --lang fr --variant fr-CA file.txt
    cat file.txt | python3 check_mechanics.py --lang es

Output: one line per finding
    line:col [lang] severity rule-id: message «snippet» [source IDs]
Severity "fix" is an error against the cited norm; "review" needs a reading
in context (style signals, homophones, AI patterns, locale-dependent cases).
Source IDs refer to SOURCES.md. Exit code: 0 no findings, 1 findings, 2 bad args.
"""
import argparse
import re
import sys

NB = "  "          # no-break space, narrow no-break space
V_ES = "aeiouáéíóúü"

# (rule_id, severity, pattern, message, sources, flags)
COMMON = [
    ("double-space", "fix", r"(?<=\S) {2,}(?=\S)", "double space", "", 0),
    ("ellipsis", "fix", r"(?<!\.)\.{4,}", "ellipsis has exactly three dots", "IT1 EN1", 0),
]
SPACE_BEFORE = ("space-before-punct", "fix", r"(?<=\S) +(?=[,.;:!?](?:\s|$))",
                "no space before punctuation", "IT1 ES13 RO1", 0)
DASH_SRC = "AI3 HZ NS"   # rule 12 in ai-patterns.md; not applied to Spanish (raya, ES10)

RULES = {
    "it": [
        ("gl-elision", "fix", r"(?<!\w)(?:gl|degl|agl|dagl|negl|sugl)['\u2019](?=[aeouàèéòù])", "plural articles do not elide: gli allievi", "IT16 IT26", re.I),
        ("lo-gli-uno", "review", r"(?<!\w)(?:il|i|un) (?=(?:s[bcdfgklmnpqrstvz]|z|gn|ps|pn|x)[^\W\d_])", "lo / gli / uno before s + consonant, z, gn, ps, pn, x", "IT23 IT16", re.I),
        ("da-elision", "review", r"(?<!\w)d['\u2019](?=[AEOUaeou])", "da never elides; di usually only before i-", "IT18 IT26", 0),
        ("E-apostrophe", "fix", r"(?<!\w)E['’](?=\s)", "write È, not E'", "IT8", 0),
        ("acute-accent", "fix", r"(?<!\w)[^\W\d_]*(?:chè|trè)(?!\w)", "acute accent: -ché, -tré (perché, ventitré)", "IT2 IT25", re.I),
        ("final-o-acute", "fix", r"[^\W\d_]ó(?!\w)", "no Italian word ends in -ó: use ò", "IT25", re.I),
        ("acute-a-i-u", "review", r"[^\W\d_][áíú](?!\w)", "a, i, u take the grave accent: à, ì, ù (some publishers allow í, ú; foreign words are fine)", "IT25", re.I),
        ("caps-apostrophe", "fix", r"(?<![\w\u2019'])(?!(?:PO|DA|FA|STA|VA|DI)[\u2019'])[A-Z]{2,}['\u2019](?![\w])", "capitals keep the accent: CITTÀ, not CITTA'", "IT8 IT25", 0),
        ("grave-e", "fix", r"(?<!\w)(?:é|cioé|caffé|té|piè)(?!\w)", "open e takes the grave accent: è, cioè, caffè, tè", "IT25", re.I),
        ("wrong-accent", "fix", r"(?<!\w)(?:quà|quì|sù|stò|fù|fà|stà|và)(?!\w)", "no accent: qua, qui, su, sto, fu; imperatives fa', sta', va'", "IT25", re.I),
        ("missing-accent", "fix", r"(?<!\w)(?:perche|poiche|affinche|benche|giacche|finche|nonche|anziche|piu|puo|gia|citta|universita|liberta|virtu|lunedi|martedi|mercoledi|giovedi|venerdi)(?!\w)", "accent required on the last syllable (perché, più, può, già, città)", "IT3", re.I),
        ("e-apostrophe-lower", "fix", r"(?<!\w)e['\u2019](?=\s)", "write è, not e'", "IT8", 0),
        ("ne-correlative", "review", r"(?<!\w)ne [^\W\d_]+(?: [^\W\d_]+)?,? ne [^\W\d_]", "if this means neither / nor, write né… né", "IT25", re.I),
        ("ne-se-accent", "fix", r"(?<!\w)(?:nè|sè)(?!\w)", "né / sé take the acute accent", "IT2 IT3", re.I),
        ("po", "fix", r"(?<!\w)pò(?!\w)", "po' with an apostrophe", "IT2", re.I),
        ("qual-e", "fix", r"\bqual['’] ?è", "qual è has no apostrophe", "IT9", re.I),
        ("pero-tuttavia", "fix", r"\bperò tuttavia\b|\bbensì invece\b", "not acceptable: pick one", "IT5", re.I),
        ("ed-euphonic", "review", r"(?<!\w)ed (?![eEèéÈÉ])[^\W\d_]",
         "euphonic d only before e", "IT6", 0),
        ("ad-euphonic", "review", r"(?<!\w)ad (?![aAàÀ]|esempio\b|hoc\b)[^\W\d_]",
         "euphonic d only before a", "IT6", 0),
        ("colon-capital", "review", r":\s+(?![«\"“])[A-ZÀ-Ý][a-zà-ý]",
         "lowercase after a colon unless direct speech, quote or proper noun", "IT11", 0),
    ],
    "en": [
        ("its-own", "fix", r"\bit['\u2019]s own\b", "its own (possessive has no apostrophe)", "EN1", re.I),
        ("a-an-vowel", "review", r"(?<!\w)[aA] (?=[aeiAEI][^\W\d_])", "an before a vowel sound (a one, a union are fine)", "EN6 EN8", 0),
        ("an-consonant", "review", r"(?<!\w)[aA]n (?=[bcdfgjklmnpqrstvwxyz][^\W\d_])", "a before a consonant sound (an hour, an honor are fine)", "EN6 EN8", 0),
        ("abbr-plural-apostrophe", "review", r"\b[A-Z]{2,}['\u2019]s\b", "no apostrophe in plurals of abbreviations (MEPs); keep if possessive", "EN1", 0),
        ("modal-of", "fix", r"\b(?:should|could|would|must|might) of\b", "use 'have'", "", re.I),
        ("alot", "fix", r"\balot\b", "a lot", "", re.I),
    ],
    "es": [
        ("monosyllable-tilde", "fix", r"(?<!\w)(?:fué|fuí|dió|vió|guión|truhán|ión|fié|huí)(?!\w)", "one-syllable words take no tilde (fue, dio, vio, guion)", "ES22 ES23", re.I),
        ("o-between-figures", "fix", r"\d\s?ó\s?\d", "no tilde on o between figures: 3 o 4", "ES24", 0),
        ("el-stressed-a", "fix", r"(?<!\w)(?:la|una) (?=(?:agua|águila|aula|alma|arma|área|hacha|habla|hambre|hada|acta|ave|ala|ancla|asa|arpa|asma)(?!\w))", "el / un before feminine stressed a- (el agua, un águila)", "ES19 ES21", re.I),
        ("acute-as-apostrophe", "fix", r"[^\W\d_]\u00b4[^\W\d_]", "the acute accent is not an apostrophe", "ES17", 0),
        ("apostrophe-decimal", "fix", r"\d['\u2019]\d", "decimal separator is a comma or point, never an apostrophe", "ES18", 0),
        ("contraction", "fix", r"(?<!\w)(?:a|de) el(?!\w)", "use al / del (El with capital = proper name: keep)", "ES3 ES4", 0),
        ("y-before-i", "fix", rf"(?<![\w¿¡])y (?=(?:[iIíÍ]|[hH][iIíÍ])[^{V_ES}\W])",
         "y becomes e before /i/", "ES1 ES16", 0),
        ("o-before-o", "fix", r"(?<!\w)o (?=[oOóÓ]|[hH][oOóÓ]|8)", "o becomes u before /o/ and before 8", "ES2", 0),
        ("solo-accent", "review", r"(?<!\w)(?:sólo|ést(?:e|a|os|as)|és(?:e|a|os|as)|aquél(?:la|los|las)?)(?!\w)",
         "no accent unless real ambiguity", "ES5 ES6", re.I),
        ("thousands-point", "review", r"(?<![\d.,])\d{1,3}(?:\.\d{3})+(?![\d.,])",
         "running text: space for thousands (RAE); keep if app-formatted (CLDR es-ES)", "ES11 LOC1", 0),
    ],
    "fr": [
        ("t-euphonic", "fix", r"-t['\u2019](?:il|elle|on)\b", "euphonic t takes hyphens: a-t-il", "FR13 FR14", re.I),
        ("si-il", "fix", r"(?<!\w)si (?=ils?(?!\w))", "s'il / s'ils", "FR11", re.I),
        ("ma-ta-sa-vowel", "review", r"(?<!\w)(?:ma|ta|sa) (?=[aeiouéèêàâîïôûù])", "mon / ton / son before a vowel (mon amie)", "FR12", re.I),
        ("elision-missing", "review", r"(?<!\w)(?:je|me|te|se|ne|que|de|le|la|jusque) (?!(?:oui|ouistiti|onze|huit)(?!\w))(?=[aeiouéèêàâîïôûù])", "elision expected before a vowel (except oui, onze, y- words)", "FR11 FR12", re.I),
        ("contraction", "review", r"(?<!\w)(?:à les?|de les?)(?!\w)",
         "au / aux / du / des, unless le / les is a pronoun", "", re.I),
        ("A-capital", "review", r"(?:^|(?<=[.!?]\s))A (?=[a-zà-ÿ])", "capital preposition: À", "FR4", re.M),
    ],
    "ro": [
        ("cedilla", "fix", r"[şţŞŢ]", "use comma-below ș ț, not the cedilla", "RO1", 0),
        ("sint", "fix", r"(?<!\w)s[îi]nt(?:em|eți|eţi)?(?!\w)", "use sunt / suntem / sunteți", "RO2", re.I),
        ("old-i-inside", "review", r"(?<![\W\d_])(?<!ne)(?<!re)(?<!pre)(?<!dez)î(?=[^\W\d_])", "î inside a word: use â (prefixed words like neînțeles keep î)", "RO1 RO2", re.I),
        ("a-circ-initial", "fix", r"(?<!\w)â(?=[^\W\d_])", "â never starts a word: use î", "RO1", re.I),
        ("insa-commas", "review", r",\s*însă\s*,", "însă inside a clause is not set off by commas", "RO3", re.I),
        ("decat-affirmative", "review", r"(?<!\w)decât(?!\w)",
         "'only' meaning: decât needs a negation, else doar / numai", "RO6", re.I),
    ],
}

FR_SPACING = {
    "fr-FR": [
        ("nbsp-before", "fix", rf"(?<![{NB}!?;])[;!?»]", "no-break (thin) space before ; ! ? »", "FR3"),
        ("nbsp-colon", "fix", rf"(?<![{NB}\d]):(?!\d)", "no-break space before :", "FR3 FR1"),
        ("nbsp-after", "fix", rf"«(?![{NB}])", "no-break space after «", "FR3 FR1"),
        ("nbsp-percent", "fix", rf"(?<=\d)%", "no-break space before %", "FR1"),
    ],
    "fr-CA": [
        ("space-before", "fix", r"(?<=\S)[  ](?=[;!?])", "fr-CA: no space before ; ! ? (thin space allowed)", "FR1 FR2"),
        ("nbsp-colon", "fix", rf"(?<![{NB}\d]):(?!\d)", "no-break space before :", "FR1 FR2"),
        ("nbsp-after", "fix", rf"«(?![{NB}])", "no-break space after «", "FR1"),
        ("nbsp-guillemet", "fix", rf"(?<![{NB}])»", "no-break space before »", "FR1"),
        ("nbsp-percent", "fix", rf"(?<=\d)%", "no-break space before %", "FR1"),
    ],
}

# AI patterns: EN list from Wikipedia (AI1); FR partly AI3; IT/ES/RO are adaptations.
AI_WORDS = {   # vocabulary density (15): EN from AI1 + NS/SS; IT/ES/FR/RO adaptations
    "en": r"additionally|align(?:s|ed)? with|boasts|bolster(?:ed|s)?|crucial|deep dive|delv(?:e|es|ing)|emphasi[sz]ing|"
          r"enduring|enhanc(?:e|es|ing)|foster(?:s|ing)?|garner(?:s|ed)?|highlight(?:s|ing)?|interplay|intricac(?:y|ies)|intricate|"
          r"landscape|meticulous(?:ly)?|pivotal|robust|showcas(?:e|es|ing)|tapestry|testament|underscor(?:e|es|ing)|valuable|vibrant|"
          r"leverag(?:e|es|ing)|utili[sz](?:e|es|ing)|facilitat(?:e|es|ing)|empower(?:s|ing)?|streamlin(?:e|es|ed|ing)|cutting-edge|"
          r"game[- ]changer|realm|beacon|multifaceted|paramount|transformative|elevat(?:e|es|ing)|embark(?:s|ing)?|supercharg(?:e|es|ing)|"
          r"harness(?:es|ing)?|unlock(?:s|ing)?|unleash(?:es|ing)?|seamless(?:ly)?|holistic|synergy|ever-evolving|world-class|best-in-class|quietly",
    "it": r"inoltre|cruciale|fondamentale|essenziale|ruolo chiave|punto di svolta|testimonianza|sottolinea|mette in evidenza|"
          r"panorama|variegat[oaie]|vibrante|sinergia|olistic[oaie]|all'avanguardia|rivoluzionari[oa]",
    "es": r"además|crucial|fundamental|papel clave|punto de inflexión|testimonio|subraya|pone de relieve|panorama|vibrante|"
          r"sinergia|holístic[oa]|de vanguardia|revolucionari[oa]",
    "fr": r"de plus|crucial|essentiel(?:le)?s?|rôle clé|tournant majeur|témoignage|souligne|met en lumière|paysage|dynamique|"
          r"synergie|holistique|de pointe|révolutionnaire",
    "ro": r"în plus|crucial[ăe]?|esențial[ăe]?|rol-cheie|punct de cotitură|mărturie|subliniază|evidențiază|peisaj|vibrant|"
          r"sinergie|holistic|de ultimă generație|revoluționar",
}
AI_PARALLEL = {   # contrast reframe (1), strong
    "en": r"\bnot (?:just|only|merely)\b[^.?!]{0,80}\bbut\b|\bit'?s not\b[^.?!]{0,60}\bit'?s\b",
    "it": r"\bnon (?:è |sono )?(?:solo|soltanto)\b[^.?!]{0,80}\bma anche\b|\bnon è\b[^.?!]{0,60}[,.] è\b",
    "es": r"\bno (?:es |son )?(?:solo|sólo)\b[^.?!]{0,80}\bsino (?:también|que)\b|\bno es\b[^.?!]{0,60}[,.] es\b",
    "fr": r"\bnon seulement\b[^.?!]{0,80}\bmais (?:aussi|également)\b|\bce n'est pas\b[^.?!]{0,60}\bc'est\b",
    "ro": r"\bnu (?:doar|numai)\b[^.?!]{0,80}\bci și\b|\bnu e\b[^.?!]{0,60}[,.] e\b",
}
# (family id, rule number in ai-patterns.md, message, {lang: regex}); all review, case-insensitive
AI_PHRASES = [
    ("ai-runup", "3", "staged run-up or canned opener: state the point", {
        "en": r"let'?s dive in|here'?s the thing|here'?s what you need to know|picture this|imagine a world|in today'?s (?:fast-paced )?world|the catch\?|honestly\?|plot twist|what most people get wrong|here'?s what nobody tells you|the truth is",
        "it": r"ecco il punto|immagina(?: un mondo)?|nel mondo (?:di oggi|frenetico)|scopriamo insieme|la verità è che|ecco cosa (?:devi sapere|nessuno ti dice)",
        "es": r"imagina(?: un mundo)?|en el mundo actual|descubramos|la verdad es que|esto es lo que (?:necesitas saber|nadie te dice)",
        "fr": r"imaginez(?: un monde)?|dans le monde d'aujourd'hui|découvrons|la vérité,? c'est que|voici ce que personne",
        "ro": r"imaginează-ți|în lumea de azi|hai să descoperim|adevărul este că|iată ce nu-ți spune nimeni"}),
    ("ai-metadiscourse", "7", "metadiscourse: delete or replace with the fact", {
        "en": r"it'?s (?:worth noting|important to note)|this distinction matters|the key point is|as you can see|in other words|that last part matters",
        "it": r"è importante (?:notare|sottolineare)|vale la pena (?:notare|sottolineare)|come si può vedere|in altre parole",
        "es": r"cabe (?:destacar|señalar)|vale la pena (?:señalar|destacar)|como se puede ver|en otras palabras",
        "fr": r"il est important de (?:noter|souligner)|il convient de souligner|comme on peut le voir|en d'autres termes",
        "ro": r"este important de (?:menționat|subliniat)|merită (?:subliniat|menționat)|după cum se (?:vede|poate vedea)|cu alte cuvinte"}),
    ("ai-ending", "9", "formula ending: end on the last concrete point", {
        "en": r"in conclusion|in summary|ultimately,|overall,|despite these challenges|the future looks bright|exciting times ahead|let that sink in|read that again|at the end of the day",
        "it": r"in conclusione|in sintesi|in definitiva|il futuro è (?:luminoso|roseo)|nonostante queste sfide",
        "es": r"en conclusión|en resumen|en definitiva|el futuro es (?:brillante|prometedor)|a pesar de estos desafíos",
        "fr": r"en conclusion|en résumé|en définitive|l'avenir s'annonce (?:radieux|prometteur)|malgré ces défis",
        "ro": r"în concluzie|pe scurt,|în final,|viitorul (?:arată|sună) (?:luminos|promițător)|în ciuda acestor provocări"}),
    ("ai-no-one", "6", "arguing with no one: remove the defence", {
        "en": r"to be clear,|don'?t get me wrong|i'?m not saying|one might be tempted|this is not to say",
        "it": r"per essere chiari|non fraintendermi|non sto dicendo che|si potrebbe essere tentati",
        "es": r"para que quede claro|no me malinterpretes|no estoy diciendo que",
        "fr": r"soyons clairs|comprenez-moi bien|je ne dis pas que",
        "ro": r"ca să fie clar|nu mă înțelege greșit|nu spun că"}),
    ("ai-announce", "22", "announcement inflation: lead with the news", {
        "en": r"(?:thrilled|excited|humbled|honou?red|delighted) to (?:announce|share)",
        "it": r"(?:siamo )?(?:entusiasti|felici|orgogliosi|lieti) di (?:annunciare|presentar\w*|condivider\w*)",
        "es": r"(?:nos complace|estamos (?:encantados|emocionados|orgullosos) de) (?:anunciar|presentar|compartir)",
        "fr": r"(?:nous sommes )?(?:ravis|fiers|heureux) (?:d'annoncer|de (?:vous )?présenter|de partager)",
        "ro": r"(?:suntem )?(?:încântați|mândri|bucuroși) să (?:anunțăm|prezentăm|împărtășim)"}),
    ("ai-filler", "24", "filler phrase or outsourced ask: write the literal thing", {
        "en": r"at the end of the day|in terms of|in order to|with that in mind|that said,|building on this|move the needle|low-hanging fruit|north star|reach out|feel free to|hope this (?:email )?finds you well|just checking in|circling back|touching base",
        "it": r"non esitare a contattarci|sentiti libero di|spero (?:che )?(?:tu stia|stiate) bene|a 360 gradi|un vero e proprio|al fine di|in un'ottica di|detto questo,",
        "es": r"no dudes en contactarnos|siéntete libre de|espero que te encuentres bien|con el fin de|dicho esto,",
        "fr": r"n'hésitez pas à nous contacter|j'espère que vous allez bien|afin de|cela dit,|à 360 degrés",
        "ro": r"nu ezita să ne contactezi|sper că ești bine|în vederea|acestea fiind spuse"}),
    ("ai-copula", "21", "avoided copula: use is / has", {
        "en": r"serves as|stands as|functions as|boasts (?:a|an|over)",
        "it": r"funge da|si configura come|si pone come|vanta (?:un|una|oltre)",
        "es": r"funge como|se erige como|se posiciona como|cuenta con (?:un|una) amplio",
        "fr": r"fait office de|se positionne comme|s'impose comme|se veut",
        "ro": r"servește drept|se constituie (?:în|ca)|se impune ca|se poziționează ca"}),
    ("ai-knowledge-limit", "29", "knowledge-limit disclaimer: state what the source shows, or cut", {
        "en": r"as of my (?:last|latest) (?:update|training)|not (?:widely|publicly|extensively) (?:documented|available)|based on available information",
        "it": r"in base alle informazioni disponibili|non (?:è )?(?:ampiamente |pubblicamente )?documentat[oa]|al momento del mio ultimo aggiornamento",
        "es": r"según la información disponible|no está (?:ampliamente )?documentad[oa]",
        "fr": r"selon les informations disponibles|n'est pas (?:largement )?documenté",
        "ro": r"pe baza informațiilor disponibile|nu este (?:larg )?documentat"}),
]
AI_CHAT = r"(?<!\w)(?:certainly!|of course!|great question!|you'?re absolutely right|i hope this helps|let me know|would you like|here is a|certo!|ottima domanda|spero (?:che )?(?:questo )?(?:ti )?sia utile|fammi sapere|¡claro!|¡excelente pregunta|espero que (?:esto )?te (?:sirva|ayude)|bien sûr !|excellente question|j'espère que cela vous aide|sigur!|întrebare excelentă|sper că te ajută)"
AI_FORMAT = [
    ("ai-bold-header", r"^\s*(?:[-*•–]|\d+\.)\s*\*\*[^*]+?(?::\*\*|\*\*\s*:)", "list item opening with a bold header and colon", "AI2 HZ"),
    ("ai-emoji-head", r"^\s*(?:[-*•–#]+\s*)?[\U0001F300-\U0001FAFF☀-➿]", "emoji at the start of a heading or list item", "AI2 HZ"),
    ("ai-asterisks", r"\*\*[^*\n]+\*\*", "markdown bold left in plain text, or bold used for emphasis", "AI2 AI3"),
    ("ai-generic-heading", r"^\s*#*\s*(?:conclusion|conclusione|conclusión|concluzie|in conclusione|en conclusión|en conclusion|în concluzie|legacy|héritage|key takeaways|overview|next steps|panoramica|prossimi passi|introduzione)\s*:?\s*$",
     "generic heading: name the content of the section", "AI1 AI3 SS"),
    ("ai-caps-dots", r"\b[a-zà-ÿ]+\.\s[a-zà-ÿ]+\.\s[a-zà-ÿ]+\.", "word. by. word. emphasis", "HZ"),
]
UNICODE_STYLED = ("unicode-styled-letters", "fix", r"[\U0001D400-\U0001D7FF]",
                  "Unicode bold/italic letters: unreadable by screen readers and search; use plain text", "SS")

MASKS = [
    r"https?://\S+", r"www\.\S+", r"\S+@\S+\.\w+",              # URLs, emails
    r"`[^`]*`",                                                  # inline code
    r"\$\{[^}]*\}", r"\{[^{}]*\}", r"%\d*\$?[sdif@]", r"\$\d+",  # placeholders
    r"<[^>]+>",                                                  # HTML tags
]
PUA = ""


def mask(line: str) -> str:
    """Replace protected spans with a private-use char of the same length."""
    for pat in MASKS:
        line = re.sub(pat, lambda m: PUA * len(m.group(0)), line)
    return line


def spanish_marks(line: str):
    for closer, opener in (("?", "¿"), ("!", "¡")):
        for m in re.finditer(re.escape(closer), line):
            start = max(line.rfind(c, 0, m.start()) for c in ".?!\n") + 1
            if opener not in line[start:m.start()]:
                yield m.start(), f"missing opening {opener}"


def build_rules(lang: str, variant: str, ai: bool):
    rules = list(COMMON)
    if lang != "fr":
        rules.append(SPACE_BEFORE)
    rules += RULES[lang]
    if lang == "fr":
        rules += [(r, s, p, m, src, 0) for r, s, p, m, src in FR_SPACING[variant]]
    if ai:
        rules.append(("ai-vocabulary", "review", rf"(?<!\w)(?:{AI_WORDS[lang]})(?!\w)",
                      "AI-vocabulary word: check density, keep only if needed", "AI1 NS SS", re.I))
        rules.append(("ai-parallelism", "review", AI_PARALLEL[lang], "contrast reframe: state the point directly", "AI1 HZ NS", re.I))
        rules.append(("ai-chat", "review", AI_CHAT, "chatbot phrase left in the text", "AI1 HZ", re.I))
        for fid, num, msg, by_lang in AI_PHRASES:
            if lang in by_lang:
                rules.append((fid, "review", rf"(?<!\w)(?:{by_lang[lang]})", f"{msg} (ai-patterns {num})", "AI1 HZ NS SS", re.I))
        rules.append(UNICODE_STYLED + (0,))
        rules += [(r, "review", p, m, src, re.I | re.M) for r, p, m, src in AI_FORMAT]
    return [(rid, sev, re.compile(p, fl), msg, src) for rid, sev, p, msg, src, fl in rules]


def check(text: str, lang: str, variant: str = "fr-FR", ai: bool = True, short: bool = False):
    compiled = build_rules(lang, variant, ai)
    findings, words, ai_hits, dashes = [], 0, 0, []
    for ln, raw in enumerate(text.splitlines(), 1):
        line = mask(raw)
        words += len(re.findall(r"[^\W\d_]+", raw))
        dashes += [(ln, m.start() + 1, raw[max(0, m.start() - 15):m.end() + 15]) for m in re.finditer(r"\u2014| \u2013 | -- ", line)]
        for rid, sev, rx, msg, src in compiled:
            for m in rx.finditer(line):
                if rid == "decat-affirmative" and re.search(r"(?<!\w)(?:(?:nu|nici|niciodată)(?!\w)|n-)", line[max(0, m.start() - 40):m.start()], re.I):
                    continue
                if rid == "ai-vocabulary":
                    ai_hits += 1
                findings.append((ln, m.start() + 1, sev, rid, msg, src, raw[max(0, m.start() - 15):m.end() + 15]))
        if lang == "es":
            for col, msg in spanish_marks(line):
                findings.append((ln, col + 1, "fix", "inverted-mark", msg, "ES9", raw[max(0, col - 25):col + 1]))
    if lang != "es" and dashes and (short or len(dashes) > 2):
        why = "short copy: no dashes" if short else f"{len(dashes)} dashes: keep at most 1-2 in long text"
        findings += [(ln, col, "review", "dash-density", f"{why}; use comma, colon, full stop or parentheses", DASH_SRC, snip)
                     for ln, col, snip in dashes]
    return sorted(findings), words, ai_hits


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lang", required=True, choices=sorted(RULES))
    ap.add_argument("--variant", default="fr-FR", choices=sorted(FR_SPACING), help="French spacing convention")
    ap.add_argument("--no-ai", action="store_true", help="skip the AI-pattern checks")
    ap.add_argument("--short", action="store_true", help="short copy (store, UI, social, email): no dashes")
    ap.add_argument("file", nargs="?", help="text file (default: stdin)")
    args = ap.parse_args()
    text = open(args.file, encoding="utf-8").read() if args.file else sys.stdin.read()
    findings, words, ai_hits = check(text, args.lang, args.variant, not args.no_ai, args.short)
    for ln, col, sev, rid, msg, src, snip in findings:
        tag = f" [{src}]" if src else ""
        print(f"{ln}:{col} [{args.lang}] {sev} {rid}: {msg} «{snip.strip()}»{tag}")
    fixes = sum(1 for f in findings if f[2] == "fix")
    density = f" · AI words {ai_hits}/{words} ({1000 * ai_hits / words:.1f} per 1000)" if words and not args.no_ai else ""
    print(f"{args.lang}: {fixes} fix · {len(findings) - fixes} review{density}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())

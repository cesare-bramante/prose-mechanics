"""Regression tests for check_mechanics.py.

Run:  python3 -m unittest discover -s tests -v
Each case states the text, the language, and the rule ids that must (or must not) fire.
"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "prose-mechanics" / "scripts"))
import check_mechanics as cm  # noqa: E402

NNB, NB = " ", " "

# (lang, variant, text, must_fire, must_not_fire)
CASES = [
    # --- Italian ---
    ("it", "fr-FR", "E' facile.", {"E-apostrophe"}, set()),
    ("it", "fr-FR", "È facile.", set(), {"E-apostrophe"}),
    ("it", "fr-FR", "Lo so perchè sì.", {"acute-accent"}, set()),
    ("it", "fr-FR", "Lo so perché sì.", set(), {"acute-accent"}),
    ("it", "fr-FR", "Né lui nè lei.", {"ne-se-accent"}, set()),
    ("it", "fr-FR", "Un pò di tempo.", {"po"}, set()),
    ("it", "fr-FR", "Un po' di tempo.", set(), {"po"}),
    ("it", "fr-FR", "Qual'è il punto?", {"qual-e"}, set()),
    ("it", "fr-FR", "Qual è il punto?", set(), {"qual-e"}),
    ("it", "fr-FR", "Ma però va bene.", set(), {"pero-tuttavia"}),          # IT5: not an error
    ("it", "fr-FR", "Però tuttavia no.", {"pero-tuttavia"}, set()),
    ("it", "fr-FR", "Lui ed io.", {"ed-euphonic"}, set()),
    ("it", "fr-FR", "Lui ed Elena.", set(), {"ed-euphonic"}),
    ("it", "fr-FR", "Ad esempio, ad Ancona.", set(), {"ad-euphonic"}),
    ("it", "fr-FR", "Vai ed {name} ok.", set(), {"ed-euphonic"}),         # placeholder masked
    ("it", "fr-FR", "Testo....", {"ellipsis"}, set()),
    ("it", "fr-FR", "Testo...", set(), {"ellipsis"}),
    ("it", "fr-FR", "Uno  due.", {"double-space"}, set()),
    ("it", "fr-FR", "Ciao , mondo.", {"space-before-punct"}, set()),
    ("it", "fr-FR", "Svolge un ruolo chiave ed è cruciale.", {"ai-vocabulary"}, set()),
    ("it", "fr-FR", "Non solo veloce, ma anche sicura.", {"ai-parallelism"}, set()),
    ("it", "fr-FR", "- **Velocità:** subito.", {"ai-bold-header", "ai-asterisks"}, set()),
    ("it", "fr-FR", "Vedi https://x.it/a:b ok.", set(), {"space-before-punct", "colon-capital"}),
    # --- Spanish ---
    ("es", "fr-FR", "Como estas?", {"inverted-mark"}, set()),
    ("es", "fr-FR", "¿Cómo estás?", set(), {"inverted-mark"}),
    ("es", "fr-FR", "Padres y hijos.", {"y-before-i"}, set()),
    ("es", "fr-FR", "Agua y hielo, matas y hierbas.", set(), {"y-before-i"}),
    ("es", "fr-FR", "¿Y Inés?", set(), {"y-before-i"}),
    ("es", "fr-FR", "Siete o ocho, 7 o 8, mujeres o hombres.", {"o-before-o"}, set()),
    ("es", "fr-FR", "Siete u ocho.", set(), {"o-before-o"}),
    ("es", "fr-FR", "Voy a el parque.", {"contraction"}, set()),
    ("es", "fr-FR", "Voy a El Salvador y leo El País.", set(), {"contraction"}),
    ("es", "fr-FR", "Sólo quiero esto.", {"solo-accent"}, set()),
    ("es", "fr-FR", "Son 12.345 personas.", {"thousands-point"}, set()),
    ("es", "fr-FR", "Son 10 000 personas y 4514 páginas.", set(), {"thousands-point"}),
    # --- French ---
    ("fr", "fr-FR", "Bonjour ! Ça va?", {"nbsp-before"}, set()),
    ("fr", "fr-FR", f"Bonjour{NNB}! Ça va{NNB}? Il a dit{NB}: «{NB}oui{NB}». 10{NB}% à 18:30.", set(),
     {"nbsp-before", "nbsp-colon", "nbsp-after", "nbsp-percent"}),
    ("fr", "fr-FR", "Il a dit : «oui».", {"nbsp-colon", "nbsp-after"}, set()),
    ("fr", "fr-FR", "Hausse de 10%.", {"nbsp-percent"}, set()),
    ("fr", "fr-CA", f"Bonjour! Ça va? Il a dit{NB}: «{NB}oui{NB}».", set(), {"space-before", "nbsp-colon"}),
    ("fr", "fr-CA", "Bonjour ! Ça va ?", {"space-before"}, set()),
    ("fr", "fr-FR", f"Voir https://x.fr/a:b?c=1 merci{NNB}!", set(), {"nbsp-colon", "nbsp-before"}),
    ("fr", "fr-FR", "Fin. A bientôt.", {"A-capital"}, set()),
    # --- Romanian ---
    ("ro", "fr-FR", "Eu şi tu.", {"cedilla"}, set()),
    ("ro", "fr-FR", "Eu și tu.", set(), {"cedilla"}),
    ("ro", "fr-FR", "Ei sînt aici.", {"sint"}, set()),
    ("ro", "fr-FR", "El, însă, a plecat.", {"insa-commas"}, set()),
    ("ro", "fr-FR", "El însă a plecat.", set(), {"insa-commas"}),
    ("ro", "fr-FR", "Am decât o soră.", {"decat-affirmative"}, set()),
    # --- English ---
    ("en", "fr-FR", "You should of known.", {"modal-of"}, set()),
    ("en", "fr-FR", "It serves as a testament to its vibrant tapestry.", {"ai-vocabulary"}, set()),
    ("en", "fr-FR", "Certainly! Let me know.", {"ai-chat"}, set()),
    ("en", "fr-FR", "The app saves your list.", set(), {"ai-vocabulary", "ai-chat", "ai-parallelism"}),
    # --- AI-pattern families (ai-patterns.md) ---
    ("it", "fr-FR", "Siamo entusiasti di annunciare la nuova app.", {"ai-announce"}, set()),
    ("it", "fr-FR", "È importante notare che funziona offline.", {"ai-metadiscourse"}, set()),
    ("it", "fr-FR", "In conclusione, provala.", {"ai-ending"}, set()),
    ("it", "fr-FR", "Immagina un mondo senza gruppi WhatsApp.", {"ai-runup"}, set()),
    ("it", "fr-FR", "Non esitare a contattarci.", {"ai-filler"}, set()),
    ("it", "fr-FR", "Per essere chiari, non vendiamo dati.", {"ai-no-one"}, set()),
    ("it", "fr-FR", "Crea un evento e invita gli amici.", set(),
     {"ai-announce", "ai-metadiscourse", "ai-ending", "ai-runup", "ai-filler", "ai-vocabulary"}),
    ("es", "fr-FR", "Cabe destacar que funciona sin conexión.", {"ai-metadiscourse"}, set()),
    ("es", "fr-FR", "Nos complace anunciar la versión 2.", {"ai-announce"}, set()),
    ("fr", "fr-FR", f"Nous sommes ravis d'annoncer la version{NNB}2.", {"ai-announce"}, set()),
    ("fr", "fr-FR", "En conclusion, essayez-la.", {"ai-ending"}, set()),
    ("ro", "fr-FR", "Suntem încântați să anunțăm versiunea 2.", {"ai-announce"}, set()),
    ("ro", "fr-FR", "În concluzie, încearc-o.", {"ai-ending"}, set()),
    ("en", "fr-FR", "We're thrilled to announce it. Let's dive in.", {"ai-announce", "ai-runup"}, set()),
    ("en", "fr-FR", "As of my last update, it is not widely documented.", {"ai-knowledge-limit"}, set()),
    ("en", "fr-FR", "Feel free to reach out.", {"ai-filler"}, set()),
    ("en", "fr-FR", "We leverage seamless synergy.", {"ai-vocabulary"}, set()),
    ("en", "fr-FR", "Every. Single. Day.", {"ai-caps-dots"}, set()),
    ("en", "fr-FR", "\U0001D5EF\U0001D5FC\U0001D5F9\U0001D5F1 text", {"unicode-styled-letters"}, set()),
    ("it", "fr-FR", "## Prossimi passi", {"ai-generic-heading"}, set()),
    ("it", "fr-FR", "Non è solo un'app, ma anche un modo di vivere.", {"ai-parallelism"}, {"un-apostrophe"}),
    ("en", "fr-FR", "The gallery serves as a hub.", {"ai-copula"}, set()),
    ("it", "fr-FR", "L'app funge da punto d'incontro.", {"ai-copula"}, set()),
    ("en", "fr-FR", "Use quotation marks rather than italics.", set(), {"ai-parallelism"}),
    ("ro", "fr-FR", "N-am decât o soră.", set(), {"decat-affirmative"}),
    ("it", "fr-FR", "## Tre decisioni entro giugno", set(), {"ai-generic-heading"}),
    # --- elision, euphony, apostrophes, contractions ---
    ("it", "fr-FR", "Fà presto e và via.", {"wrong-accent"}, set()),
    ("it", "fr-FR", "Fa' presto, va' via, dà una mano.", set(), {"wrong-accent"}),
    ("it", "fr-FR", "Gl'allievi e degl'amici.", {"gl-elision"}, set()),
    ("it", "fr-FR", "Gli allievi e gl'Italiani.", set(), {"gl-elision"}),
    ("it", "fr-FR", "Il sciopero e i zii.", {"lo-gli-uno"}, set()),
    ("it", "fr-FR", "Lo sciopero, gli zii, il social.", set(), {"lo-gli-uno"}),
    ("it", "fr-FR", "Vengo d'Assisi.", {"da-elision"}, set()),
    ("it", "fr-FR", "D'inverno nevica.", set(), {"da-elision"}),
    ("es", "fr-FR", "La agua y una águila.", {"el-stressed-a"}, set()),
    ("es", "fr-FR", "El agua, la misma agua, esta agua.", set(), {"el-stressed-a"}),
    ("es", "fr-FR", "Son 28'57 euros.", {"apostrophe-decimal"}, set()),
    ("es", "fr-FR", "Es d\u00b4Ors.", {"acute-as-apostrophe"}, set()),
    ("fr", "fr-FR", f"A-t\u2019il dit si il vient{NNB}?", {"t-euphonic", "si-il"}, set()),
    ("fr", "fr-FR", f"A-t-il dit s'il vient{NNB}?", set(), {"t-euphonic", "si-il"}),
    ("fr", "fr-FR", "Je ai vu ma amie.", {"elision-missing", "ma-ta-sa-vowel"}, set()),
    ("fr", "fr-FR", "Le oui et le onze, le héros.", set(), {"elision-missing"}),
    ("en", "fr-FR", "The app and it's own data.", {"its-own"}, set()),
    ("en", "fr-FR", "An apple, an hour, a union, a one-time deal.", set(), {"a-an-vowel", "an-consonant"}),
    ("en", "fr-FR", "A apple and an dog.", {"a-an-vowel", "an-consonant"}, set()),
    # --- accents and né / ne ---
    ("it", "fr-FR", "Non ho ne tempo ne voglia.", {"ne-correlative"}, set()),
    ("it", "fr-FR", "Non ho né tempo né voglia, ne hai?", set(), {"ne-correlative", "ne-se-accent"}),
    ("it", "fr-FR", "Finchè e trentatrè.", {"acute-accent"}, set()),
    ("it", "fr-FR", "Finché, nonché, trentatré, però, caffè.", set(), {"acute-accent", "final-o-acute"}),
    ("it", "fr-FR", "Così è andò.", set(), {"final-o-acute", "acute-a-i-u"}),
    ("it", "fr-FR", "Cosí, virtú, andó.", {"acute-a-i-u", "final-o-acute"}, set()),
    ("it", "fr-FR", "Lui é qui, cioé al caffé.", {"grave-e"}, set()),
    ("it", "fr-FR", "Lui è qui, cioè al caffè, perché.", set(), {"grave-e"}),
    ("it", "fr-FR", "LA CITTA' E PERCHE'.", {"caps-apostrophe"}, set()),
    ("it", "fr-FR", "UN PO' DI CITTÀ, DELL'ANNO, FA' PRESTO.", set(), {"caps-apostrophe"}),
    ("ro", "fr-FR", "Âlt.", {"a-circ-initial"}, set()),
    ("it", "fr-FR", "Quà, quì, sù, stò, fù.", {"wrong-accent"}, set()),
    ("it", "fr-FR", "Qua, qui, su, sto, fu, lì, là.", set(), {"wrong-accent"}),
    ("it", "fr-FR", "Perche piu tardi in citta?", {"missing-accent"}, set()),
    ("it", "fr-FR", "Il pero e la pera.", set(), {"missing-accent"}),
    ("it", "fr-FR", "Lui e' qui.", {"e-apostrophe-lower"}, set()),
    ("es", "fr-FR", "Fué y dió el guión.", {"monosyllable-tilde"}, set()),
    ("es", "fr-FR", "Fue y dio el guion; él dé té.", set(), {"monosyllable-tilde"}),
    ("es", "fr-FR", "Entre 3 ó 4 días.", {"o-between-figures"}, set()),
    ("ro", "fr-FR", "Rîu și cînd.", {"old-i-inside"}, set()),
    ("ro", "fr-FR", "Râu, când, neînțeles, reîncălzi, a coborî, în.", set(), {"old-i-inside", "a-circ-initial"}),
]


class CheckerTests(unittest.TestCase):
    def test_cases(self):
        for lang, variant, text, must, must_not in CASES:
            with self.subTest(lang=lang, text=text):
                fired = {f[3] for f in cm.check(text, lang, variant)[0]}
                self.assertTrue(must <= fired, f"missing {must - fired}; fired {fired}")
                self.assertFalse(must_not & fired, f"false positive {must_not & fired}")

    def test_dashes(self):
        one = "Bello \u2014 davvero."
        three = "A \u2014 b \u2014 c \u2014 d."
        fired = lambda t, **k: {f[3] for f in cm.check(t, "it", **k)[0]}
        self.assertNotIn("dash-density", fired(one))               # long text: one dash is fine
        self.assertIn("dash-density", fired(one, short=True))      # short copy: none
        self.assertIn("dash-density", fired(three))                # more than two
        self.assertNotIn("dash-density", {f[3] for f in cm.check("Lo dijo \u2014claro\u2014 ayer \u2014 y \u2014 ya.", "es", short=True)[0]})  # raya

    def test_density(self):
        _, words, hits = cm.check("Crucial and pivotal and robust.", "en")
        self.assertEqual((words, hits), (5, 3))


if __name__ == "__main__":
    unittest.main()

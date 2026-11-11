"""Automatische Tests für die Dialoglogik (laufen ohne Roboter).

Start:  python -m unittest -v
"""
import unittest

import dialogue
from dialogue import classify_yes_no, run_checkin


def durchlauf(antworten, mit_gesten=True):
    """Spielt den Dialog mit vorgegebenen Antworten durch.

    Sind die Antworten aufgebraucht, antwortet der "Nutzer" mit leerem Text.
    Rückgabe: (Ausgaben von RUDI, ausgelöste Gesten, Ergebnis)
    """
    vorrat = iter(antworten)
    ausgaben = []
    gesten = []

    def ask(prompt):
        return next(vorrat, "")

    ergebnis = run_checkin(
        ask=ask,
        say=ausgaben.append,
        gesture=gesten.append if mit_gesten else None,
    )
    return ausgaben, gesten, ergebnis


class TestBegruessung(unittest.TestCase):
    def test_begruessung_wird_ausgegeben(self):
        ausgaben, _, _ = durchlauf(["gut", "ja"])
        self.assertEqual(ausgaben[0], dialogue.GREETING)

    def test_freundliche_antwort_auf_befinden(self):
        ausgaben, _, _ = durchlauf(["schlecht", "ja"])
        self.assertIn(dialogue.FEELING_REPLY, ausgaben)


class TestTrinkfrage(unittest.TestCase):
    def test_ja_loest_passende_antwort_aus(self):
        ausgaben, gesten, ergebnis = durchlauf(["gut", "Ja"])
        self.assertIn(dialogue.DRINK_YES, ausgaben)
        self.assertNotIn(dialogue.DRINK_NO, ausgaben)
        self.assertIs(ergebnis["getrunken"], True)
        self.assertIn("yes", gesten)

    def test_nein_loest_passende_antwort_aus(self):
        ausgaben, gesten, ergebnis = durchlauf(["gut", "Nein"])
        self.assertIn(dialogue.DRINK_NO, ausgaben)
        self.assertNotIn(dialogue.DRINK_YES, ausgaben)
        self.assertIs(ergebnis["getrunken"], False)
        self.assertIn("no", gesten)


class TestUnerwarteteEingaben(unittest.TestCase):
    def test_unklare_antwort_wird_nachgefragt(self):
        ausgaben, _, ergebnis = durchlauf(["gut", "kekse", "ja"])
        self.assertIn(dialogue.DRINK_UNCLEAR, ausgaben)
        self.assertIn(dialogue.DRINK_YES, ausgaben)
        self.assertIs(ergebnis["getrunken"], True)

    def test_leere_eingaben_brechen_freundlich_ab(self):
        ausgaben, _, ergebnis = durchlauf(["", "", "   ", ""])
        self.assertIn(dialogue.DRINK_SKIP, ausgaben)
        self.assertIsNone(ergebnis["getrunken"])
        self.assertEqual(ausgaben.count(dialogue.DRINK_UNCLEAR),
                         dialogue.MAX_DRINK_ATTEMPTS - 1)
        self.assertEqual(ausgaben[-1], dialogue.GOODBYE)

    def test_dreimal_unsinn_bricht_ab(self):
        ausgaben, _, ergebnis = durchlauf(["gut", "kekse", "vielleicht", "hmm"])
        self.assertIn(dialogue.DRINK_SKIP, ausgaben)
        self.assertIsNone(ergebnis["getrunken"])

    def test_eingabe_ende_stuerzt_nicht_ab(self):
        def ask(prompt):
            raise EOFError

        ausgaben = []
        ergebnis = run_checkin(ask=ask, say=ausgaben.append)
        self.assertEqual(ausgaben[-1], dialogue.GOODBYE)
        self.assertIsNone(ergebnis["getrunken"])


class TestGesamtablauf(unittest.TestCase):
    def test_dialog_laeuft_vollstaendig_durch(self):
        for antworten in (["gut", "ja"], ["gut", "nein"], [], ["x", "y", "z", "w"]):
            with self.subTest(antworten=antworten):
                ausgaben, _, _ = durchlauf(antworten)
                self.assertEqual(ausgaben[0], dialogue.GREETING)
                self.assertEqual(ausgaben[-1], dialogue.GOODBYE)

    def test_reihenfolge_der_gesten_bei_ja(self):
        _, gesten, _ = durchlauf(["gut", "ja"])
        self.assertEqual(gesten, ["greet", "happy", "yes", "goodbye"])

    def test_ohne_gestenfunktion_kein_absturz(self):
        ausgaben, gesten, _ = durchlauf(["gut", "ja"], mit_gesten=False)
        self.assertEqual(gesten, [])
        self.assertEqual(ausgaben[-1], dialogue.GOODBYE)


class TestJaNeinErkennung(unittest.TestCase):
    def test_ja_varianten(self):
        for text in ("ja", "Ja!", "  JA  ", "klar"):
            with self.subTest(text=text):
                self.assertEqual(classify_yes_no(text), "ja")

    def test_nein_varianten(self):
        for text in ("nein", "Nein danke", "nö", "ich habe nicht"):
            with self.subTest(text=text):
                self.assertEqual(classify_yes_no(text), "nein")

    def test_unklar(self):
        for text in ("", "   ", None, "vielleicht", "kekse"):
            with self.subTest(text=text):
                self.assertIsNone(classify_yes_no(text))


if __name__ == "__main__":
    unittest.main()
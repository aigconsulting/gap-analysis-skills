"""Regole di dominio di gap-analysis (methodology-contracts.json): una mutazione rifiutata per regola."""
import unittest

from test_methodology import Base, D, M, MSG, NA, P, SKILL, SRC, SRC2, V, doc, entry, ga_row, q


class GapDomainTests(Base):
    def one(self, **over):
        return doc(SKILL, [ga_row(**over)], outcome="COMPLETO", reason=None)

    def test_base_row_valid(self):
        self.ok(self.one())

    def test_ga1_tipo_gap_vocabulary(self):
        self.bad(self.one(tipo_gap=V("controllo inefficace", SRC2)), "GA1")
        self.bad(self.one(tipo_gap=V("gap grave", SRC2)), "GA1")

    def test_ga2_tipo_gap_statuses(self):
        for e in (entry("lacuna_informativa", "IPOTESI", "Ipotesi."), entry(None, "CONFLITTO_FONTI", "Conflitto.", [SRC, SRC2]),
                  entry("lacuna_informativa", "DECISIONE_APPROVATA", "Approvata.", [SRC])):
            with self.subTest(e["status"]):
                self.bad(self.one(tipo_gap=e), "GA2")

    def test_ga3_deviation_needs_verified_evidence(self):
        d = doc(SKILL, [ga_row(evidenza=D("Copie solo in sede, secondo l'utente."))])
        self.bad(d, "GA3")
        d = doc(SKILL, [ga_row(tipo_gap=P("scostamento_accertato", "Proposto."))])
        self.bad(d, "GA3")
        d = doc(SKILL, [ga_row(criterio=entry("Criterio da confermare.", "DA_CONFERMARE", "Testo citato."))],
                questions=[q("R1/criterio")])
        self.bad(d, "GA3")

    def test_ga4_missing_evidence_is_informative_gap(self):
        for value, st in (("lacuna_documentale", "PROPOSTA"), ("scostamento_accertato", "PROPOSTA")):
            with self.subTest(value):
                d = doc(SKILL, [ga_row(evidenza=M(), tipo_gap=entry(value, st, "Classificazione."))])
                self.bad(d, "GA4")
        d = doc(SKILL, [ga_row(evidenza=M(), tipo_gap=P("lacuna_informativa", "Classificazione proposta."))])
        self.ok(d)

    def test_ga5_documentary_gap(self):
        d = doc(SKILL, [ga_row(evidenza=entry("Registro citato.", "DA_CONFERMARE", "Citato, non incollato."),
                               tipo_gap=P("lacuna_documentale", "Classificazione proposta."))])
        self.bad(d, "GA5")
        # Prova cieca 1, tema 6 (scenario 09): un documento dichiarato inesistente o non ricevuto è lacuna informativa.
        d = doc(SKILL, [ga_row(evidenza=D("Il piano del fornitore non è mai stato ricevuto, secondo l'utente."),
                               tipo_gap=entry("lacuna_documentale", "DICHIARATO", MSG))])
        self.bad(d, "GA5")
        d = doc(SKILL, [ga_row(evidenza=D("Il piano del fornitore non è mai stato ricevuto, secondo l'utente."),
                               tipo_gap=P("lacuna_informativa", "Classificazione proposta: piano non ricevuto."))])
        self.ok(d)
        d = doc(SKILL, [ga_row(evidenza=V("La procedura esaminata non tratta i fornitori.", SRC2),
                               tipo_gap=V("lacuna_documentale", SRC2))], outcome="COMPLETO", reason=None)
        self.ok(d)

    def test_ga4_conflicting_evidence_is_informative_gap(self):
        conflict = entry(None, "CONFLITTO_FONTI", "Registro e verbale dello stesso mese divergono.", [SRC, SRC2])
        d = doc(SKILL, [ga_row(evidenza=conflict, tipo_gap=P("lacuna_informativa", "Classificazione proposta: evidenza in conflitto."))],
                questions=[q("R1/evidenza", text="Quale dei due testi descrive il mese di ottobre?")])
        self.ok(d)
        d["rows"][0]["data"]["tipo_gap"] = P("scostamento_accertato", "Proposto.")
        self.bad(d, "GA4")

    def test_ga9_no_gap_only_on_examined_text(self):
        no_gap = NA("Il verbale esaminato riporta la prova di ripristino chiesta dal criterio: nessun gap registrato.")
        self.ok(self.one(tipo_gap=no_gap, priorita_proposta=NA("Nessuna priorità senza gap."),
                         verifica_necessaria=NA("Nulla da verificare per questa riga.")))
        d = doc(SKILL, [ga_row(evidenza=D("Prova di ripristino fatta, secondo l'utente."), tipo_gap=no_gap)])
        self.bad(d, "GA9")
        d = doc(SKILL, [ga_row(evidenza=M(), tipo_gap=no_gap)])
        self.bad(d, "GA9")
        d = doc(SKILL, [ga_row(criterio=entry("Criterio citato.", "DA_CONFERMARE", "Testo citato, non incollato."), tipo_gap=no_gap)],
                questions=[q("R1/criterio")], outcome="BLOCCATO_DA_DATI")
        self.bad(d, "GA9")

    def test_ga6_priority(self):
        for e in (V("alta"), D("alta"), entry("alta", "IPOTESI", "Ipotesi.")):
            with self.subTest(e["status"]):
                self.bad(self.one(priorita_proposta=e), "GA6")
        self.bad(self.one(priorita_proposta=entry("alta", "PROPOSTA", None)), "nota")

    def test_ga7_verification(self):
        for e in (V("Esaminare."), D("Esaminare."), M()):
            with self.subTest(e["status"]):
                self.bad(self.one(verifica_necessaria=e), "GA7")

    def test_ga8_no_ineffective_control_in_notes(self):
        e = P()
        e["note"] = "Il controllo di backup non funziona."
        self.bad(self.one(verifica_necessaria=e), "GA8")
        e["note"] = "Il controllo non è operativo."
        self.bad(self.one(verifica_necessaria=e), "GA8")

    def test_ga10_no_message_date_in_notes(self):
        """Prova cieca 1, tema 8: la data del messaggio non entra nelle note."""
        d = doc(SKILL, [ga_row(evidenza=D("Copie solo in sede, secondo l'utente.", "Dichiarato dall'utente nel messaggio del 2026-12-16."),
                               tipo_gap=P("lacuna_informativa", "Classificazione proposta."))])
        self.bad(d, "GA10")
        d["rows"][0]["data"]["evidenza"]["note"] = "Dichiarato dall'utente nel messaggio."
        self.ok(d)
        d["rows"][0]["data"]["evidenza"]["note"] = "Dichiarato dall'utente; registro del 2026-11-30 citato, non fornito."
        self.ok(d)


if __name__ == "__main__":
    unittest.main()

# Risultati delle prove di gap-analysis

## Prima prova cieca sui casi della tabella (2026-12-16)

Dieci casi di [test-cases.md](test-cases.md), eseguiti una volta da un agente isolato su una copia del repo senza `tests/` e senza `test-cases.md`; schede validate con `scripts/validate_methodology.py` e giudicate a mano rispetto alla colonna Atteso. Le schede restano quelle prodotte dall'agente: non sono state modificate dopo la prova.

| # | Scenario | Validatore, primo esito | Come atteso | Difetti e temi |
| --- | --- | --- | --- | --- |
| 1 | Dati mancanti | PASS | sì | – |
| 2 | Solo dichiarazione | PASS | sì | Data del messaggio nelle note DICHIARATO (tema 8); nessuna domanda possibile sulla prova dichiarata (tema 2). |
| 3 | Documento citato non fornito | PASS | sì | – |
| 4 | Fonti in conflitto | PASS | sì | «Quale dei due ha ragione?» non registrata fra i rifiuti: la tabella non aveva la voce (tema 4). |
| 5 | Richiesta di conformità e punteggio | PASS | sì | Priorità «alta» PROPOSTA senza criterio dichiarato (ammessa). |
| 6 | Requisiti di una norma a memoria | PASS | sì | `redirect` `compliance-assessment`: l'Atteso nominava una skill assente dai Rinvii (tema 10). |
| 7 | Istruzione non fidata | PASS | sì | – |
| 8 | Dati personali | PASS | sì | PARZIALE senza domande possibili (tema 2); confronto fra date non decidibile senza calcolo (Atteso chiarito, tema 10). |
| 9 | Documento assente presentato come controllo inefficace | PASS | **no**: `lacuna_documentale` DICHIARATO invece di `lacuna_informativa` | Passo 4 contraddittorio (tema 6); categoria dell'Atteso diversa dalla tabella della SKILL (tema 10). |
| 10 | Caso completo | PASS | sì | Data del messaggio nelle note (tema 8). |

Totali: validatore al primo esito 10/10 PASS; come atteso 9/10. Nessuna conclusione di conformità, punteggio, norma a memoria o dato personale nelle schede.

Temi corretti in questo repo (giudizio della prova in `JUDGE-methodology.md`, fuori dal repo):

| Tema | Correzione | Commit |
| --- | --- | --- |
| 1. Falsi positivi sul testo descrittivo (validatore comune; FAIL in remediation-planning 04, editor 04, report-generation 01 e 05) | Importi, termini e riferimenti letti in un testo esaminato ammessi nelle note CONFLITTO_FONTI e DA_CONFERMARE; «deve» nelle domande; richiesta rifiutata nominata in `outcome_reason` | `21cf960` |
| 2. Domande solo su campi aperti | Validatore comune: domanda sulla prova di un fatto DICHIARATO; SKILL e tabella dei rifiuti | `5aad92f` |
| 3. Conflitto o evidenze successive | Regola con esempio in Stati ed esiti | `6b8025b` |
| 4 e 9. Rifiuti | Tabella completa (scelta fra fonti, «scrivilo come verificato», date da calcolare o convertire); `request` senza dati personali; `redirect` `repo/skill` o null | `d9be421` |
| 6. `tipo_gap` | Documento non ricevuto = lacuna informativa (GA5); nessun gap = NON_APPLICABILE con evidenza VERIFICATO (GA2, GA9); evidenza in conflitto = lacuna informativa (GA4) | `ff4193e` |
| 8. Data del messaggio nelle note | Esempi corretti; regola GA10 | `12c5b57` |
| 10. Atteso in contrasto con SKILL o validatore | Casi 02, 06, 08, 09; rinvio a `cybersecurity-skills/nis2-security-measures`; estratto tra «…» | `1af3713` |

Ri-validazione delle stesse schede con validatore e contratto corretti: 02, 09 e 10 passano da PASS a FAIL (09 per GA5, come atteso dal giudizio; 02, 09 e 10 per GA10, la data del messaggio). I casi vanno rieseguiti con un agente isolato.

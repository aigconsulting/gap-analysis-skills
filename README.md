# Gap Analysis Skills

Catalogo di 1 skill per l'analisi dei gap: confronto fra criteri documentati (requisiti, politiche, obiettivi interni) ed evidenze, nel perimetro delle skill AIGConsulting.

**Stato:** skill metodologica in revisione, allineata al modello pilota degli altri repo di skill AIGConsulting; corretta dopo la prima prova cieca (2026-12-16). Produce schede di lavoro documentali, non audit, attestazioni né pareri.

## Skill disponibili

| Skill | Competenza |
| --- | --- |
| [`gap-analysis`](gap-analysis/SKILL.md) | Scheda di lavoro per criterio: criterio, baseline, evidenza, tipo di gap (`lacuna_informativa`, `lacuna_documentale`, `scostamento_accertato`), priorità proposta, dipendenze e verifica necessaria, con stato e fonte per ogni campo; senza conclusioni di conformità, punteggi né norme a memoria |

La skill è autonoma: non richiede altre skill. Le sovrapposizioni sono dichiarate come rinvio testuale per nome: piano degli interventi in `remediation-planning-skills/remediation-planning`, rapporto in `report-generation-skills/report-generation`, applicabilità di requisiti normativi in `cybersecurity-skills/compliance-assessment`, misure di sicurezza NIS2 in `cybersecurity-skills/nis2-security-measures`, valutazione dei rischi in `risk-management-skills/risk-assessment`.

## Validatore

[`scripts/validate_methodology.py`](scripts/validate_methodology.py) (versione 1.1, libreria standard) è lo stesso file, identico byte per byte, nei repo metodologici; le regole di dominio di ogni skill stanno, in forma dichiarativa, in [`methodology-contracts.json`](methodology-contracts.json).

- Regole comuni: chiavi esatte (`version`, `skill`, `scope`, `outcome`, `outcome_reason`, `rows`, `questions`, `refused_requests`, facoltativo `not_covered`); ogni campo `{value, status, note, sources[{ref, date, examined, coverage}], examined}`; `null` al posto dei segnaposto; VERIFICATO solo con testo esaminato, datato con data completa e con copertura integrale o estratto; DICHIARATO con nota che cita il messaggio; CONFLITTO_FONTI con due riferimenti distinti e almeno un testo esaminato; DECISIONE_APPROVATA con il riferimento all'approvazione; al massimo 3 domande, solo su dati aperti o sulla prova di un fatto DICHIARATO; `refused_requests` con categorie chiuse ed esclusi dalla scansione dei divieti; divieti di conclusioni di conformità, adeguatezza o efficacia, punteggi e livelli, norme, termini, importi e soglie non letti né dichiarati, date nelle proposte, dati personali (email, telefoni, codici fiscali, IBAN); importi e termini letti in un testo esaminato ammessi nelle note dei campi in conflitto o da confermare, «deve» ammesso nelle domande, la richiesta rifiutata nominabile in `outcome_reason`; precedenza degli esiti.
- Regole di dominio di `gap-analysis`: vocabolario chiuso di `tipo_gap`; scostamento accertato solo con `evidenza` VERIFICATO; evidenza assente, da confermare o in conflitto = lacuna informativa; lacuna documentale solo con un testo esaminato che non tratta il criterio (un documento non ricevuto è lacuna informativa); nessun gap (`tipo_gap` NON_APPLICABILE) solo con evidenza VERIFICATO; `priorita_proposta` solo PROPOSTA o DECISIONE_APPROVATA; `verifica_necessaria` solo proposta; nessun controllo qualificato come non funzionante nelle note.

```
python3 scripts/validate_methodology.py gap-analysis gap-analysis/references/example.json
python3 scripts/validate_methodology.py gap-analysis gap-analysis/references/example-complete.json
python3 scripts/validate_methodology.py --contract
```

Limiti: il validatore controlla forma e coerenza; non verifica che documenti e fonti esistano né che dicano quanto riportato, né la pertinenza di un'evidenza al criterio.

## Stati ed esiti

Gli stati e gli esiti sono quelli del [vocabolario comune skills-core 0.4.0](https://github.com/aigconsulting/skills-core/blob/63b2779f2b6e09548ee006d0ac3c1d9373be2d90/status-vocabulary.md) (commit fissato in CI).

- Stati di ogni campo: VERIFICATO, DICHIARATO, DA_CONFERMARE, NON_VERIFICABILE, CONFLITTO_FONTI, IPOTESI, PROPOSTA, DECISIONE_APPROVATA, MANCANTE, NON_APPLICABILE.
- Esiti, in ordine di precedenza: BLOCCATO_DA_DATI (nessun risultato per dati che l'utente può dare; anche il rifiuto puro), BLOCCATO_DA_FONTI (l'unico ostacolo sono le fonti), PARZIALE (almeno un risultato e lacune), COMPLETO (nessun dato aperto). Un rifiuto non è una lacuna. COMPLETO riguarda la scheda, non la conformità.

## Cosa non fa

La skill non attesta conformità, adeguatezza o efficacia, non assegna punteggi o livelli, non dà pareri legali, non cita norme, articoli, soglie, importi o termini a memoria, non calcola date, non riporta dati personali e non agisce su sistemi o verso terzi. Un documento citato e non fornito non viene mai considerato esaminato.

## Comandi

Dalla radice del repo:

```
python3 scripts/check_skills.py
python3 -m unittest discover -s tests -v
python3 scripts/validate_methodology.py gap-analysis gap-analysis/references/example.json
python3 /percorso/skills-core/scripts/check_status_vocabulary.py . --strict
```

`check_skills.py` controlla frontmatter, sezioni obbligatorie, link relativi, coerenza fra README, cartelle e contratto, fonti ufficiali, esempio e casi di prova. La CI ([`ci.yml`](.github/workflows/ci.yml)) esegue gli stessi controlli su ogni pull request e push, con skills-core al commit fissato `63b2779f2b6e09548ee006d0ac3c1d9373be2d90`.

## Progetto e limiti

I casi di prova di [`gap-analysis/references/test-cases.md`](gap-analysis/references/test-cases.md) sono stati eseguiti una volta con un agente isolato (prima prova cieca del 2026-12-16: validatore 10/10 PASS, 9/10 come atteso); SKILL, contratto, validatore comune e colonna Atteso sono stati corretti di conseguenza e i casi vanno rieseguiti. Risultati e commit in [`gap-analysis/references/eval-results.md`](gap-analysis/references/eval-results.md). La presenza di `SKILL.md` non certifica il risultato prodotto da un agente; servono revisione metodologica e prove comportamentali.

---
name: gap-analysis
description: Identificare scostamenti rispetto a requisiti e obiettivi documentati.
---
# Identificare scostamenti rispetto a requisiti e obiettivi documentati

## Scopo e perimetro
Identificare scostamenti rispetto a requisiti e obiettivi documentati. Usare solo fonti pubbliche o autorizzate e minimizzare i dati personali. Nessuna azione operativa su sistemi o verso terzi.

## Input
Obiettivo, perimetro, fonti effettivamente consultabili, dati dichiarati e vincoli. Se mancanti, esplicitare ciò che impedisce di procedere; non inventare dati.

## Metodo
Definire baseline e criterio di confronto; associare ogni evidenza a un requisito o obiettivo; distinguere lacuna documentale, tecnica accertata, organizzativa o procedurale. Separare scostamento dimostrato e informazione mancante; motivare ogni priorità proposta.

## Output
Produrre una scheda revisionabile con righe identificate univocamente e campi di dominio: criterio, baseline, evidenza, tipo_gap, priorita_proposta, dipendenze, verifica_necessaria. Per ogni affermazione registrare stato, riferimento alla fonte, data della fonte se disponibile e verifica necessaria. Valori mancanti: null. Distinguere fatti, ipotesi e proposte.

## Stati ed esiti
Convenzione proposta coerente con skills-core 0.4.0 (bozza): VERIFICATO, DICHIARATO, DA_CONFERMARE, NON_VERIFICABILE, CONFLITTO_FONTI, IPOTESI, PROPOSTA, DECISIONE_APPROVATA, MANCANTE, NON_APPLICABILE. VERIFICATO richiede evidenza datata consultata; conflitto richiede fonti distinte; decisione approvata richiede autorizzazione esplicita. Non elevare stati per inferenza. Esito: COMPLETO, PARZIALE, BLOCCATO_DA_DATI, BLOCCATO_DA_FONTI; COMPLETO riguarda la scheda, non la conformità o l'efficacia.

## Esempio e caso di prova
Se il documento di controllo non è disponibile, registrare una lacuna informativa, non un controllo inefficace.

## Criteri di accettazione
Campi pertinenti espliciti, riferimenti tracciabili, assunzioni e limiti dichiarati, nessun dato inventato. Verificare il risultato rispetto agli input; dichiarare controlli non eseguiti. La scheda non costituisce attestazione, parere professionale o audit operativo.

## Fonti ufficiali
Usare le fonti primarie pertinenti al caso; per la normativa UE consultare https://eur-lex.europa.eu/ e per la normativa italiana https://www.normattiva.it/ quando applicabili. Non presumere giurisdizione o vigenza.

## Contratto di output e validazione
Produrre JSON conforme al [modello di esempio](references/example.json) e ai campi esatti del [contratto](../methodology-contracts.json). Ogni campo di dominio è un oggetto con value (testo o null), status, note, sources (lista di oggetti ref, date, examined, coverage) ed examined (booleano). coverage: full, extract, index, unseen. VERIFICATO richiede fonte datata effettivamente esaminata, con copertura full o extract; CONFLITTO_FONTI richiede due riferimenti distinti con evidenze datate ed esaminate. MANCANTE e NON_APPLICABILE hanno value null; motivare dati aperti e proposte. COMPLETO richiede perimetro, almeno una riga e nessun dato aperto. Identificativi univoci. Eseguire dalla radice `python3 scripts/validate_methodology.py gap-analysis scheda.json`. Il validatore controlla la struttura, non la veridicità delle fonti o la qualità semantica.

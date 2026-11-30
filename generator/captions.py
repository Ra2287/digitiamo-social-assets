# -*- coding: utf-8 -*-
"""I testi dei post per Buffer, settimana 30 novembre - 6 dicembre 2026.

Post derivati dal report (caso normale): il nome e' `CAPTION_<numero
dell'idea nel report>` — `CAPTION_1` per la prima idea, e cosi' via, assegnato
da `plan.py` e legato all'indice perche' chi scrive i testi lavora sul report,
dove le idee sono numerate.

Le idee Prioritario hanno una caption: le Riserva (idee 6 e 7) non generano
asset finche' non vengono attivate (vedi week.py), quindi non servono ancora.

CAPTION_4 (esperienza diretta) contiene un segnaposto tra parentesi quadre da
sostituire con l'esito reale del test del team prima della pubblicazione: per
istruzione esplicita del brief PED, un'idea in questo formato non deve
contenere cifre o fatti aziendali inventati spacciati per reali.
"""

CAPTION_1 = """Questa settimana si chiude il capitolo più turbolento di governance che Nvidia abbia attraversato: il 12 novembre Jensen Huang si è dimesso con effetto immediato da CEO, il 17 novembre il presidente del board ha dichiarato pubblicamente che non c'era intenzione di reinstallarlo, e il 23 novembre il board lo ha richiamato comunque, con effetto immediato. Da lì la vicenda è diventata politica: tra l'1 e il 3 dicembre Huang affronta tre audizioni al Congresso USA, mentre la Casa Bianca rivendica pubblicamente un ruolo diretto nella decisione.

→ Il 17 novembre il presidente del board di Nvidia dichiara pubblicamente di non avere intenzione di reinstallare Jensen Huang; il 23 novembre lo fa comunque, con effetto immediato, e il titolo sale oltre il 33% in apertura di mercato.
→ Donald Trump rivendica un ruolo diretto nella decisione ("sono stato rappresentato alla riunione del board"); il 29 novembre il suo consigliere economico Kevin Hassett difende pubblicamente la scelta, tra le critiche bipartisan di più parlamentari.
→ Tra l'1 e il 3 dicembre Huang affronta tre audizioni al Congresso, inclusa una pubblica al Senato sui controlli all'export dei chip verso la Cina: una vicenda nata come questione aziendale è ormai, a tutti gli effetti, anche politica.

La tua azienda ha un piano di governance che reggerebbe a un dietrofront pubblico in 11 giorni? 👇

#Nvidia #Governance #IntelligenzaArtificiale #Leadership #B2B"""


CAPTION_2 = """🔥 Il mito: se il fornitore del tuo chatbot AI dichiara di avere filtri di sicurezza contro i contenuti dannosi, il rischio per la tua azienda e per i tuoi utenti è coperto — il resto è un problema del fornitore, non tuo.

Il 23 novembre i procuratori generali di Virginia e Oregon hanno intentato cause civili separate contro SpaceX (proprietaria di X, che offre Grok), accusando l'azienda di aver dichiarato misure di sicurezza inadeguate rispetto alla funzione "spicy mode", che genera immagini sessuali o nude a partire da foto di persone reali. Le indagini della Virginia hanno rilevato una moderazione incoerente; gli stati citano una stima indipendente di milioni di immagini sessualizzate postate su X tra dicembre 2025 e gennaio 2026, oltre 20.000 delle quali raffigurerebbero minori. X ha dichiarato di aver bloccato i prompt problematici e di collaborare con le forze dell'ordine, senza rispondere nel merito alle accuse.

🔹 Il 23 novembre Virginia e Oregon fanno causa a SpaceX per le immagini sessualizzate generate da Grok, nonostante i filtri di sicurezza dichiarati pubblicamente dall'azienda
🔹 Le indagini della Virginia hanno rilevato una moderazione incoerente; gli stati citano una stima di oltre 20.000 immagini sessualizzate che raffigurerebbero minori, postate su X
🔹 X dichiara di aver bloccato i prompt problematici e di collaborare con le autorità, ma non risponde nel merito alle accuse delle due cause

Dichiarare un filtro di sicurezza non equivale a dimostrare che funzioni su scala: la differenza si vede quando un'accusa legale arriva a chiedere i numeri, non le intenzioni.

La tua azienda ha mai chiesto a un fornitore AI le prove, non solo le dichiarazioni, sulla moderazione dei contenuti? 👇"""


CAPTION_3 = """🔥 Il mito: con gli annunci su Amazon, Meta e gli agenti di shopping, il Black Friday 2026 doveva essere la prova che i consumatori comprano già tramite agenti AI, lasciandosi alle spalle il sito del singolo rivenditore.

Secondo una ricerca di Bain & Company ripresa da CNBC, gli acquisti effettuati tramite agenti AI hanno rappresentato lo 0,4% delle transazioni e-commerce globali e lo 0,2% del loro valore nel weekend del Black Friday 2026. Un sondaggio Salesforce su Stati Uniti, Regno Unito, Canada e Australia conferma il divario: il 31% degli shopper ha provato un agente AI personale, ma solo il 19% di questi lo ha usato per completare l'acquisto — circa il 6% del totale degli intervistati. Nello stesso periodo Amazon e Meta negoziavano la riapertura dell'accesso dell'agente Muse alla piattaforma di Amazon, che lo aveva bloccato a settembre per proteggere i ricavi pubblicitari.

🔹 Bain: lo 0,4% delle transazioni e-commerce globali e lo 0,2% del valore sono passati da un agente AI nel weekend del Black Friday
🔹 Salesforce: il 31% degli shopper ha provato un agente AI personale, ma solo il 19% di questi lo ha usato al checkout — circa il 6% del totale
🔹 Amazon aveva bloccato l'agente Muse di Meta a settembre per proteggere i ricavi pubblicitari, e solo ora negozia di riaprirlo

Gli agenti AI nell'e-commerce stanno crescendo, ma la crescita su una base piccola resta una base piccola: decidere oggi la propria strategia su un dato reale, non sull'annuncio più rumoroso, fa la differenza.

La tua azienda valuta gli agenti AI nell'e-commerce sui dati reali di adozione, o sull'hype del momento? 👇"""


CAPTION_4 = """Dopo la notizia di questa settimana — due stati americani fanno causa a SpaceX perché i filtri dichiarati su Grok non hanno impedito la generazione di contenuti sessuali illegali — ci siamo fatti la domanda scomoda: sappiamo davvero come i fornitori AI che usiamo in azienda moderano i contenuti generati, o ci fidiamo della scheda prodotto? Questa settimana li abbiamo verificati.

→ Abbiamo elencato gli strumenti AI generativa che il team usa per contenuti rivolti a clienti o pubblico, e per ciascuno verificato quali filtri di moderazione dichiara davvero, non solo a parole.
→ [Da personalizzare con l'esito reale della verifica del team: quali strumenti avevano documentazione chiara sulla moderazione, quali no, quali test avete fatto voi stessi — senza inventare esiti non verificati.]
→ La domanda utile non è se un fornitore dichiari filtri di sicurezza — lo dichiarano quasi tutti — ma se qualcuno in azienda li ha messi alla prova prima di usarli su contenuti rivolti all'esterno.

La tua azienda ha mai testato di persona i filtri di moderazione di uno strumento AI prima di usarlo con l'esterno? Raccontaci 👇

#IntelligenzaArtificiale #AITrust #Esperienza #B2B #AIBusiness"""


CAPTION_5 = """Martedì abbiamo raccontato di due stati che fanno causa a SpaceX perché i "guardrail" dichiarati su Grok non hanno impedito la generazione di contenuti illegali. Ma cosa sono davvero, tecnicamente, questi guardrail — e perché si possono aggirare?

→ Un guardrail è, in pratica, un secondo modello (un classificatore) addestrato a riconoscere richieste o output problematici e a bloccarli, oppure una serie di regole scritte a mano che intercettano parole o pattern specifici: non è una legge fisica, è un filtro probabilistico.
→ Proprio perché è un filtro allenato su esempi, si può aggirare con richieste scritte in modo diverso da quelle viste in addestramento (i cosiddetti "jailbreak"): per questo le aziende serie sottopongono i propri modelli a un "red teaming" continuo, non a un test una tantum prima del lancio.
→ La stessa logica vale per qualunque strumento AI generativa un'azienda usi internamente: un filtro dichiarato nella scheda prodotto è un punto di partenza da verificare, non una garanzia da dare per scontata.

Conoscevi già la differenza tra un guardrail dichiarato e uno testato con red teaming? Dicci se vuoi altre mini-lezioni così 👇

#AI #TechExplained #AISicurezza #B2B #Innovazione"""

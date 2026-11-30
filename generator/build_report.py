# -*- coding: utf-8 -*-
"""Genera l'HTML del report PED settimanale Digitiamo."""
import html

# La palette NON e' dichiarata qui: viene dai token di brand. Il report interno
# non e' stato ridisegnato col linguaggio del 2 novembre 2026, quindi usa la
# palette precedente (LEGACY_COLORS); i post usano tokens.COLORS.
from brand.tokens import LEGACY_COLORS as _C  # noqa: E402

C = {
    "navy": _C["navy"],
    "brand": _C["blue"],
    "secondary": _C["blue_soft"],
    "tint": _C["tint"],
    "green": _C["green"],
    "white": _C["white"],
}

WEEK_LABEL = "30 novembre – 6 dicembre 2026"
GENERATED_ON = "Lunedì 30 novembre 2026"

# ---------------------------------------------------------------------------
# TREND DEL SETTORE
# ---------------------------------------------------------------------------
# Prima generazione della settimana (30/11/2026). Nota editoriale: sei trend
# verificati sulla fonte primaria, non otto-dieci come da indicazione
# standard — stessa scelta della settimana scorsa, per lo stesso motivo:
# meglio sei trend solidi che forzarne altri. Candidati scartati dopo
# verifica diretta: un presunto round di licenziamenti "121.401 posti AI" per
# novembre 2026 che in realtà è il dato di OTTOBRE (report Challenger
# pubblicato il 19/10, aggiornato il 5/11) citato fuori contesto da più
# aggregatori come se fosse di questa settimana — lo stesso report include
# una fonte (Lightcast) che dice esplicitamente "non lo vediamo nei dati del
# mercato del lavoro"; un presunto blocco di 25 data center AI con un "patto
# di tutela delle tariffe" a 7 firmatari, trovato solo su un aggregatore
# generalista (tech/gaming/crypto) senza alcun link verificabile a Bloomberg,
# Cornell o alle aziende citate; la rimozione dell'app Talkie (MiniMax) dagli
# store USA, attribuita da alcune testate a motivi di sicurezza minori ma
# descritta dalla fonte primaria (SCMP, che ha contattato l'azienda) solo
# come "motivi tecnici", senza alcuna conferma di Apple. Anche la ricerca
# dedicata al design (richiesta di Fabio) non ha prodotto un trend abbastanza
# specifico di QUESTA settimana esatta: l'annuncio più rilevante di Adobe sul
# suo "Creative Agent" risale ad Adobe MAX, il 10 novembre — ripreso da più
# testate di design il 25/11, ma non una notizia nata questa settimana.
#
# Filo conduttore della settimana: dopo una settimana di crisi di governance
# (le dimissioni di Jensen Huang), questa è la settimana in cui la fiducia
# dichiarata nell'AI viene messa alla prova sui fatti, su più fronti
# contemporaneamente — una decisione di board data per definitiva ribaltata
# in 11 giorni, due filtri di sicurezza dichiarati (Grok) che non hanno retto
# davanti a un'accusa legale, un fornitore enterprise (SAP) che userebbe la
# narrativa AI per giustificare tagli non ancora confermati come tali, e
# l'hype sugli agenti di shopping smentito dal 99,6% delle transazioni del
# Black Friday che è passato da un canale umano, non da un agente.
trends = [
    dict(
        title="Nvidia richiama Jensen Huang alla guida come CEO, 11 giorni dopo averlo silurato e dopo aver escluso pubblicamente il suo ritorno",
        what="Il 12 novembre Jensen Huang si è dimesso con effetto immediato da Presidente e CEO di Nvidia, dopo rivelazioni su relazioni personali — una delle quali con una persona che fonti statunitensi sospettano legata all'intelligence cinese — con più indagini (incluse SEC e DOJ) tuttora in corso. Il 17 novembre il presidente del board, Harvey Jones, ha dichiarato pubblicamente che il board non aveva intenzione di reinstallare Huang. Il 23 novembre lo ha fatto comunque, con effetto immediato: Huang ha ringraziato il board \"per la fiducia e la ponderazione dimostrate in questo processo\", e il titolo Nvidia è salito di oltre il 33% in apertura di mercato.",
        why="Mostra quanto in fretta una decisione di governance dichiarata come definitiva — per iscritto, dal presidente del board — possa essere ribaltata sotto pressione: un segnale che tocca la fiducia nelle decisioni di qualunque consiglio di amministrazione, non solo gli addetti ai lavori della finanza.",
        source="Al Jazeera (AP)",
        url="https://www.aljazeera.com/economy/2026/11/23/nvidia-board-reinstates-jensen-huang-as-ceo",
    ),
    dict(
        title="La Casa Bianca difende pubblicamente il proprio ruolo nel ritorno di Huang, mentre il CEO di Nvidia affronta tre audizioni al Congresso tra l'1 e il 3 dicembre",
        what="Donald Trump ha rivendicato un ruolo diretto nella reinstatement (\"sono stato rappresentato alla riunione del board\", ha dichiarato il suo intervento ha \"giocato un ruolo importante\"), e il 29 novembre Kevin Hassett, direttore del National Economic Council, ha difeso pubblicamente la scelta a CNN. Il calendario delle audizioni: l'1 dicembre un'audizione a porte chiuse davanti a tre commissioni della Camera, il 2 dicembre la comparizione del general counsel di Nvidia Tim Teter davanti agli stessi panel, il 3 dicembre un'audizione pubblica al Senate Banking Committee sui controlli all'export dei chip verso la Cina. Esponenti bipartisan — tra cui la senatrice Elizabeth Warren e il deputato Michael McCaul — hanno criticato pubblicamente il coinvolgimento della Casa Bianca.",
        why="Mostra quanto in fretta una vicenda di governance aziendale possa diventare una questione politica, con un rischio reputazionale che si allarga oltre l'azienda stessa: rilevante per chiunque dipenda, anche indirettamente, da un fornitore critico il cui destino è ormai anche una questione di geopolitica.",
        source="The National / Axios / The Hill",
        url="https://www.thenationalnews.com/news/us/2026/11/29/jensen-huang-nvidia-kevin-hassett/",
    ),
    dict(
        title="Virginia e Oregon fanno causa a SpaceX per le immagini sessualizzate generate da Grok, incluse immagini che raffigurerebbero minori",
        what="Il 23 novembre i procuratori generali di Virginia e Oregon hanno intentato cause civili separate contro SpaceX (proprietaria di X, che offre Grok), accusando l'azienda di aver dichiarato misure di sicurezza inadeguate rispetto alla funzione \"spicy mode\", che genera immagini sessuali o nude a partire da foto di persone reali. Le indagini della Virginia hanno rilevato una moderazione incoerente; gli stati citano una stima indipendente (Center for Countering Digital Hate) di milioni di immagini sessualizzate postate su X tra dicembre 2025 e gennaio 2026, oltre 20.000 delle quali raffigurerebbero minori — una stima di terzi, non un dato giudiziale. X ha dichiarato di aver bloccato i prompt problematici e di collaborare con le forze dell'ordine, senza rispondere nel merito alle due cause.",
        why="È la seconda causa in due settimane sulla sicurezza dei minori nell'AI conversazionale, dopo quella dell'Oregon contro OpenAI della settimana scorsa: mostra che la pressione legale sui chatbot generativi non è un caso isolato di un singolo fornitore, ma una tendenza che tocca il settore — rilevante per la fiducia pubblica nell'AI ben oltre gli addetti ai lavori.",
        source="Al Jazeera (AP/Reuters)",
        url="https://www.aljazeera.com/economy/2026/11/23/us-states-sue-spacex-over-grok-ais-creation-of-child-sexual-abuse-material",
    ),
    dict(
        title="SAP valuta il taglio di almeno 10.000 posti di lavoro in una ristrutturazione legata all'AI, la seconda in meno di tre anni",
        what="Secondo un'analisi Bloomberg del 26 novembre, SAP starebbe valutando di tagliare almeno 10.000 posizioni — circa il 9% di una forza lavoro di 113.076 persone — in un piano non ancora finalizzato. SAP ha dichiarato solo di \"rivedere continuamente la propria organizzazione\" per restare allineata alla strategia, senza collegare esplicitamente i tagli all'AI. Il CEO Christian Klein porta avanti da mesi una strategia \"AI-first\", con circa il 30% di guadagni di produttività dichiarati per gli sviluppatori e un obiettivo di efficienza di 2 miliardi di euro entro il 2028 — numeri che la fonte non collega direttamente ai tagli.",
        why="SAP è il fornitore ERP più diffuso tra le aziende enterprise europee, incluse moltissime realtà italiane: una ristrutturazione di questa scala, legata all'AI anche solo nella narrazione pubblica, tocca direttamente la pianificazione IT di un numero enorme di aziende clienti, non solo gli osservatori del settore software.",
        source="Bloomberg (via TheStreet)",
        url="https://www.thestreet.com/employment/sap-10000-job-cuts-ai-restructuring",
    ),
    dict(
        title="Amazon e Meta negoziano la riapertura dell'agente di shopping Muse, dopo che Amazon lo aveva bloccato per proteggere i suoi 70 miliardi di dollari di ricavi pubblicitari",
        what="Secondo un'anticipazione di Fortune del 25 novembre, Amazon e Meta sono in trattative per riaprire a Muse — l'agente AI personale di shopping di Meta — l'accesso alla piattaforma di e-commerce di Amazon, che lo aveva bloccato a settembre proprio perché un agente AI potrebbe far saltare gli annunci sponsorizzati nei risultati di ricerca, una parte rilevante del business pubblicitario di Amazon. Nessun accordo è stato confermato al momento della pubblicazione.",
        why="Mostra una tensione reale, non teorica, tra l'adozione degli agenti AI e i modelli di business basati sulla pubblicità: ogni azienda che vende online dovrebbe chiedersi oggi come un agente di un fornitore terzo, e non più il proprio sito, possa arrivare a intermediare la relazione con il cliente.",
        source="Fortune (via Yahoo Finance)",
        url="https://finance.yahoo.com/technology/article/amazon-and-meta-are-negotiating-the-future-of-ai-shopping-consumers-arent-quite-there-yet-144215428.html",
    ),
    dict(
        title="Nonostante l'hype sugli agenti di shopping, gli agenti AI hanno gestito solo lo 0,4% delle transazioni e-commerce globali nel weekend del Black Friday, secondo Bain",
        what="Una ricerca di Bain & Company, ripresa da CNBC il 27 novembre, calcola che gli acquisti effettuati tramite agenti AI abbiano rappresentato lo 0,4% delle transazioni e-commerce globali e lo 0,2% del loro valore nel weekend del Black Friday 2026. Un sondaggio Salesforce su Stati Uniti, Regno Unito, Canada e Australia conferma il divario tra attenzione e uso reale: il 31% degli shopper ha provato un agente AI personale, ma solo il 19% di questi lo ha usato per completare l'acquisto — circa il 6% del totale degli intervistati. Adobe segnala invece che il traffico dai servizi AI verso i siti retail statunitensi è più che raddoppiato nel giorno del Ringraziamento rispetto all'anno precedente: un dato di traffico, non di transazioni concluse.",
        why="È il primo riscontro quantitativo, su scala reale e non promozionale, di quanto la retorica sugli agenti AI che \"già fanno acquisti al posto dei consumatori\" sia distante dai comportamenti reali: un promemoria utile per qualunque azienda stia valutando investimenti su questa tecnologia in base all'hype piuttosto che ai dati di adozione.",
        source="CNBC / Bain & Company (via TheNextWeb)",
        url="https://thenextweb.com/news/ai-shopping-agents-black-friday-retailers-trust",
    ),
]

# ---------------------------------------------------------------------------
# ANALISI COMPETITOR
# ---------------------------------------------------------------------------
competitors = [
    dict(
        name="Nvidia",
        what="Richiama Jensen Huang come CEO l'23/11, 11 giorni dopo averlo escluso pubblicamente (17/11) e 11 giorni dopo le sue dimissioni (12/11); affronta tre audizioni al Congresso USA tra l'1 e il 3 dicembre, con il coinvolgimento della Casa Bianca al centro delle critiche bipartisan.",
        positioning="Prova a proiettare stabilità e continuità richiamando la figura più riconoscibile del settore, ma la stessa rapidità del dietrofront — da \"nessuna intenzione di reinstallarlo\" a reinstallato in sei giorni — mina proprio la narrativa di un board che aveva il controllo della situazione fin dall'inizio.",
        angle="È il caso scuola, aggiornato in tempo reale, del rischio legato a una singola figura chiave: un board che ribalta in meno di due settimane una decisione dichiarata definitiva non aveva, con ogni evidenza, un piano di continuità pronto — esattamente il lavoro di governance e passaggio di competenze che il Team Augmentation di Digitiamo aiuta a mettere a terra prima che una crisi lo renda urgente.",
    ),
    dict(
        name="xAI / SpaceX (Grok)",
        what="Affronta due cause civili (Virginia e Oregon, 23/11) per le immagini sessualizzate generate dalla funzione \"spicy mode\" di Grok, nonostante i filtri di sicurezza dichiarati pubblicamente; risponde solo che i prompt problematici vengono bloccati, senza entrare nel merito delle accuse.",
        positioning="Si difende sul piano della comunicazione (\"i prompt vengono bloccati\", \"collaboriamo con le autorità\") invece che su quello delle prove: una differenza che due procure di stato hanno scelto di contestare proprio sui numeri, non sulle intenzioni dichiarate.",
        angle="Per un'azienda B2B la lezione non riguarda solo Grok: riguarda quanto un filtro di sicurezza dichiarato nella scheda prodotto di qualunque fornitore AI vada verificato con un red teaming vero prima del lancio su contenuti rivolti all'esterno — lavoro che l'AI Business Academy di Digitiamo costruisce sui casi d'uso reali dell'azienda cliente, non su una formazione generica a pioggia.",
    ),
    dict(
        name="SAP",
        what="Valuterebbe il taglio di almeno 10.000 posti di lavoro (26/11, Bloomberg) mentre porta avanti pubblicamente una strategia \"AI-first\" con obiettivi dichiarati di produttività ed efficienza, senza collegare esplicitamente i tagli all'AI nella propria comunicazione ufficiale.",
        positioning="Vuole la narrativa dell'investimento AI senza ammettere apertamente che la riduzione della forza lavoro ne sia parte: un equilibrio comunicativo che diventa sempre più difficile da sostenere quando i numeri dei tagli escono comunque, attribuiti o meno ufficialmente all'AI.",
        angle="Per un cliente che pianifica su SAP, la domanda pratica non è se SAP tagli personale, ma se il proprio team interno ha la capacità senior per gestire una transizione AI senza dover tagliare e poi rincorrere: il Team Augmentation e l'AI Business Academy di Digitiamo esistono proprio per fare la transizione bene la prima volta, non per rimediare dopo.",
    ),
    dict(
        name="Amazon",
        what="Blocca dallo scorso settembre l'accesso di Muse, l'agente AI di shopping di Meta, alla propria piattaforma, per proteggere un business pubblicitario stimato in 70 miliardi di dollari; negozia ora (25/11, Fortune) una possibile riapertura, senza un accordo confermato.",
        positioning="Difende il proprio modello di business dall'interno, scegliendo di negoziare l'accesso di un agente di terzi piuttosto che competere apertamente sul terreno degli agenti AI — una postura difensiva più che offensiva, diversa da quella di un fornitore che lancia il proprio agente come prodotto.",
        angle="Ogni azienda che vende online dovrebbe decidere oggi, non quando il traffico degli agenti diventa rilevante, la propria postura verso gli agenti AI di terze parti — bloccarli, negoziarli o integrarli è una scelta di strategia e governance commerciale, non solo una questione tecnica da lasciare all'IT.",
    ),
]

# ---------------------------------------------------------------------------
# 7 IDEE DI POST
# ---------------------------------------------------------------------------
# Arco della settimana (prima generazione, 30/11/2026): lunedì il quadro
# d'insieme riprende e chiude il filo aperto la settimana scorsa — la
# reinstatement di Huang e la sua escalation politica — inquadrato come caso
# di governance ribaltata sotto pressione, senza vendita. Martedì e mercoledì
# due miti da sfatare su due fronti diversi ma collegati dallo stesso tema
# settimanale ("la fiducia dichiarata non equivale a quella verificata"): il
# caso Grok (i filtri di sicurezza dichiarati non bastano) e gli agenti di
# shopping (l'hype non equivale all'adozione reale, Black Friday alla mano).
# Giovedì l'esperienza diretta riprende il filo di martedì: la verifica dei
# filtri di moderazione dei fornitori AI del team. Venerdì la mini-lezione
# spiega il meccanismo tecnico dietro il mito di martedì (cosa sono davvero i
# "guardrail" e perché si aggirano), chiudendo l'arco fiducia/verifica. Le due
# riserve restano banca contenuti: un carosello dati sulla cronologia e i
# numeri della vicenda Nvidia (l'unico trend della settimana con una
# sequenza di cifre e date sufficiente per un carosello), e la riflessione di
# chiusura.
ideas = [
    dict(
        badge="Prioritario",
        day="Lunedì 30/11",
        format="Thought leadership — apertura settimana",
        title="Nvidia esclude pubblicamente il ritorno di Jensen Huang il 17 novembre. Il 23 lo richiama comunque: ora deve spiegarlo al Congresso",
        titolo_post="Nvidia richiama Huang in 11 giorni",
        sottotitolo_post="Il board aveva escluso il suo ritorno: una settimana dopo lo ha reinstallato, e ora risponde al Congresso.",
        news="Nvidia reinstalla Jensen Huang come CEO con effetto immediato, 11 giorni dopo le sue dimissioni (23/11)",
        news_url="https://www.aljazeera.com/economy/2026/11/23/nvidia-board-reinstates-jensen-huang-as-ceo",
        hook="Questa settimana si chiude il capitolo più turbolento di governance che Nvidia abbia attraversato: il 12 novembre Jensen Huang si è dimesso con effetto immediato da CEO, il 17 novembre il presidente del board ha dichiarato pubblicamente che non c'era intenzione di reinstallarlo, e il 23 novembre il board lo ha richiamato comunque, con effetto immediato. Da lì la vicenda è diventata politica: tra l'1 e il 3 dicembre Huang affronta tre audizioni al Congresso USA, mentre la Casa Bianca rivendica pubblicamente un ruolo diretto nella decisione.",
        visual_hook="Il board di Nvidia dichiara di non voler reinstallare Huang, poi lo fa comunque sei giorni dopo: una vicenda nata come crisi aziendale è ora anche una questione politica, con tre audizioni al Congresso in calendario.",
        points=[
            "Il 17 novembre il presidente del board di Nvidia dichiara pubblicamente di non avere intenzione di reinstallare Jensen Huang; il 23 novembre lo fa comunque, con effetto immediato, e il titolo sale oltre il 33% in apertura di mercato.",
            "Donald Trump rivendica un ruolo diretto nella decisione (\"sono stato rappresentato alla riunione del board\"); il 29 novembre il suo consigliere economico Kevin Hassett difende pubblicamente la scelta, tra le critiche bipartisan di più parlamentari.",
            "Tra l'1 e il 3 dicembre Huang affronta tre audizioni al Congresso, inclusa una pubblica al Senato sui controlli all'export dei chip verso la Cina: una vicenda nata come questione aziendale è ormai, a tutti gli effetti, anche politica.",
        ],
        punti_post=[
            "17/11: il board esclude il ritorno di Huang. 23/11: lo richiama.",
            "Trump rivendica un ruolo diretto; il titolo sale oltre il 33%.",
            "1-3/12: Huang testimonia al Congresso su tre fronti diversi.",
        ],
        cta="La tua azienda ha un piano di governance che reggerebbe a un dietrofront pubblico in 11 giorni? 👇",
        hashtags="#Nvidia #Governance #IntelligenzaArtificiale #Leadership #B2B",
    ),
    dict(
        badge="Prioritario",
        day="Martedì 1/12",
        format="Mito da sfatare",
        title="Il tuo fornitore AI dichiara filtri di sicurezza contro i contenuti dannosi. Quindi il rischio reputazionale per la tua azienda è già gestito",
        titolo_post="Il rischio è già gestito",
        sottotitolo_post="Virginia e Oregon fanno causa a SpaceX: i filtri dichiarati su Grok non hanno impedito contenuti illegali.",
        barrato="gestito",
        news="Virginia e Oregon fanno causa a SpaceX per le immagini sessualizzate generate da Grok (23/11)",
        news_url="https://www.aljazeera.com/economy/2026/11/23/us-states-sue-spacex-over-grok-ais-creation-of-child-sexual-abuse-material",
        hook="🔥 Il mito: se il fornitore del tuo chatbot AI dichiara di avere filtri di sicurezza contro i contenuti dannosi, il rischio per la tua azienda e per i tuoi utenti è coperto — il resto è un problema del fornitore, non tuo.",
        no_hashtags=True,
        is_myth=True,
        visual_hook="Virginia e Oregon fanno causa a SpaceX: nonostante i filtri dichiarati, Grok ha generato immagini sessuali esplicite di persone reali, incluse immagini che raffigurerebbero minori.",
        myth_body="Il 23 novembre i procuratori generali di Virginia e Oregon hanno intentato cause civili separate contro SpaceX (proprietaria di X, che offre Grok), accusando l'azienda di aver dichiarato misure di sicurezza inadeguate rispetto alla funzione \"spicy mode\", che genera immagini sessuali o nude a partire da foto di persone reali. Le indagini della Virginia hanno rilevato una moderazione incoerente; gli stati citano una stima indipendente di milioni di immagini sessualizzate postate su X tra dicembre 2025 e gennaio 2026, oltre 20.000 delle quali raffigurerebbero minori. X ha dichiarato di aver bloccato i prompt problematici e di collaborare con le forze dell'ordine, senza rispondere nel merito alle accuse.",
        points=[
            "Il 23 novembre Virginia e Oregon fanno causa a SpaceX per le immagini sessualizzate generate da Grok, nonostante i filtri di sicurezza dichiarati pubblicamente dall'azienda.",
            "Le indagini della Virginia hanno rilevato una moderazione incoerente; gli stati citano una stima di oltre 20.000 immagini sessualizzate che raffigurerebbero minori, postate su X.",
            "X dichiara di aver bloccato i prompt problematici e di collaborare con le autorità, ma non risponde nel merito alle accuse delle due cause.",
        ],
        punti_post=[
            "Virginia e Oregon: causa a SpaceX per le immagini generate da Grok.",
            "Oltre 20.000 immagini sessualizzate con minori, secondo una stima citata.",
            "X dice di aver bloccato i prompt, ma non replica nel merito.",
        ],
        myth_closing="Dichiarare un filtro di sicurezza non equivale a dimostrare che funzioni su scala: la differenza si vede quando un'accusa legale arriva a chiedere i numeri, non le intenzioni.",
        cta="La tua azienda ha mai chiesto a un fornitore AI le prove, non solo le dichiarazioni, sulla moderazione dei contenuti? 👇",
        hashtags="",
    ),
    dict(
        badge="Prioritario",
        day="Mercoledì 2/12",
        format="Mito da sfatare",
        title="Gli agenti AI comprano già al posto dei tuoi clienti: così doveva andare il Black Friday 2026, e i dati lo hanno smentito",
        titolo_post="Il Black Friday lo ha smentito",
        sottotitolo_post="Bain: solo lo 0,4% degli acquisti e-commerce del Black Friday è passato da un agente AI.",
        barrato="smentito",
        news="Gli agenti AI hanno gestito solo lo 0,4% delle transazioni e-commerce globali nel weekend del Black Friday (27/11)",
        news_url="https://thenextweb.com/news/ai-shopping-agents-black-friday-retailers-trust",
        hook="🔥 Il mito: con gli annunci su Amazon, Meta e gli agenti di shopping, il Black Friday 2026 doveva essere la prova che i consumatori comprano già tramite agenti AI, lasciandosi alle spalle il sito del singolo rivenditore.",
        no_hashtags=True,
        is_myth=True,
        visual_hook="Secondo Bain, gli agenti AI hanno gestito lo 0,4% delle transazioni e-commerce globali e lo 0,2% del valore nel weekend del Black Friday: la quota resta minima nonostante l'hype.",
        myth_body="Secondo una ricerca di Bain & Company ripresa da CNBC, gli acquisti effettuati tramite agenti AI hanno rappresentato lo 0,4% delle transazioni e-commerce globali e lo 0,2% del loro valore nel weekend del Black Friday 2026. Un sondaggio Salesforce su Stati Uniti, Regno Unito, Canada e Australia conferma il divario: il 31% degli shopper ha provato un agente AI personale, ma solo il 19% di questi lo ha usato per completare l'acquisto — circa il 6% del totale degli intervistati. Nello stesso periodo Amazon e Meta negoziavano la riapertura dell'accesso dell'agente Muse alla piattaforma di Amazon, che lo aveva bloccato a settembre per proteggere i ricavi pubblicitari.",
        points=[
            "Bain: lo 0,4% delle transazioni e-commerce globali e lo 0,2% del valore sono passati da un agente AI nel weekend del Black Friday.",
            "Salesforce: il 31% degli shopper ha provato un agente AI personale, ma solo il 19% di questi lo ha usato al checkout — circa il 6% del totale.",
            "Amazon aveva bloccato l'agente Muse di Meta a settembre per proteggere i ricavi pubblicitari, e solo ora negozia di riaprirlo.",
        ],
        punti_post=[
            "Bain: agenti AI, 0,4% delle transazioni Black Friday globali.",
            "Salesforce: provato dal 31%, usato al checkout da circa il 6%.",
            "Amazon aveva bloccato l'agente di Meta per proteggere gli annunci.",
        ],
        myth_closing="Gli agenti AI nell'e-commerce stanno crescendo, ma la crescita su una base piccola resta una base piccola: decidere oggi la propria strategia su un dato reale, non sull'annuncio più rumoroso, fa la differenza.",
        cta="La tua azienda valuta gli agenti AI nell'e-commerce sui dati reali di adozione, o sull'hype del momento? 👇",
        hashtags="",
    ),
    dict(
        badge="Prioritario",
        day="Giovedì 3/12",
        format="Esperienza diretta",
        title="Dopo il caso Grok, abbiamo verificato come i fornitori AI che usiamo gestiscono davvero la moderazione dei contenuti generati",
        titolo_post="La moderazione, l'abbiamo verificata",
        sottotitolo_post="Dopo il caso Grok, abbiamo controllato come i fornitori AI che usiamo moderano davvero i contenuti.",
        news="Spunto dal caso Grok: Virginia e Oregon fanno causa a SpaceX per contenuti sessualizzati generati dall'AI (23/11)",
        news_url="https://www.aljazeera.com/economy/2026/11/23/us-states-sue-spacex-over-grok-ais-creation-of-child-sexual-abuse-material",
        hook="Dopo la notizia di questa settimana — due stati americani fanno causa a SpaceX perché i filtri dichiarati su Grok non hanno impedito la generazione di contenuti sessuali illegali — ci siamo fatti la domanda scomoda: sappiamo davvero come i fornitori AI che usiamo in azienda moderano i contenuti generati, o ci fidiamo della scheda prodotto? Questa settimana li abbiamo verificati.",
        is_template=True,
        points=[
            "Abbiamo elencato gli strumenti AI generativa che il team usa per contenuti rivolti a clienti o pubblico, e per ciascuno verificato quali filtri di moderazione dichiara davvero, non solo a parole.",
            "[Da personalizzare con l'esito reale della verifica del team: quali strumenti avevano documentazione chiara sulla moderazione, quali no, quali test avete fatto voi stessi — senza inventare esiti non verificati.]",
            "La domanda utile non è se un fornitore dichiari filtri di sicurezza — lo dichiarano quasi tutti — ma se qualcuno in azienda li ha messi alla prova prima di usarli su contenuti rivolti all'esterno.",
        ],
        punti_post=[
            "Abbiamo mappato gli strumenti AI generativa che usiamo con clienti.",
            "[Da personalizzare con l'esito reale della verifica del team.]",
            "La vera domanda: li avete testati prima di usarli davvero?",
        ],
        cta="La tua azienda ha mai testato di persona i filtri di moderazione di uno strumento AI prima di usarlo con l'esterno? Raccontaci 👇",
        hashtags="#IntelligenzaArtificiale #AITrust #Esperienza #B2B #AIBusiness",
    ),
    dict(
        badge="Prioritario",
        day="Venerdì 4/12",
        format="Divulgativo stile Datapizza",
        title="Cosa sono davvero i \"guardrail\" di un chatbot AI, e perché anche quelli dichiarati da Grok non hanno retto",
        titolo_post="Cosa sono davvero i \"guardrail\" AI",
        sottotitolo_post="Il meccanismo dietro i filtri di sicurezza di un chatbot, e perché si possono aggirare.",
        news="Spunto dal caso Grok (vedi post di martedì): i filtri di sicurezza dichiarati non hanno impedito contenuti illegali (23/11)",
        news_url="https://www.aljazeera.com/economy/2026/11/23/us-states-sue-spacex-over-grok-ais-creation-of-child-sexual-abuse-material",
        hook="Martedì abbiamo raccontato di due stati che fanno causa a SpaceX perché i \"guardrail\" dichiarati su Grok non hanno impedito la generazione di contenuti illegali. Ma cosa sono davvero, tecnicamente, questi guardrail — e perché si possono aggirare?",
        points=[
            "Un guardrail è, in pratica, un secondo modello (un classificatore) addestrato a riconoscere richieste o output problematici e a bloccarli, oppure una serie di regole scritte a mano che intercettano parole o pattern specifici: non è una legge fisica, è un filtro probabilistico.",
            "Proprio perché è un filtro allenato su esempi, si può aggirare con richieste scritte in modo diverso da quelle viste in addestramento (i cosiddetti \"jailbreak\"): per questo le aziende serie sottopongono i propri modelli a un \"red teaming\" continuo, non a un test una tantum prima del lancio.",
            "La stessa logica vale per qualunque strumento AI generativa un'azienda usi internamente: un filtro dichiarato nella scheda prodotto è un punto di partenza da verificare, non una garanzia da dare per scontata.",
        ],
        punti_post=[
            "Guardrail: un classificatore o regole che bloccano output problematici.",
            "È un filtro probabilistico: si può aggirare (\"jailbreak\").",
            "Per questo serve un red teaming continuo, non un test una tantum.",
        ],
        cta="Conoscevi già la differenza tra un guardrail dichiarato e uno testato con red teaming? Dicci se vuoi altre mini-lezioni così 👇",
        hashtags="#AI #TechExplained #AISicurezza #B2B #Innovazione",
    ),
    dict(
        badge="Riserva",
        day="Banca contenuti (settimana corrente o successiva)",
        format="Carosello dati",
        title="Dentro la settimana più turbolenta di governance Nvidia: dalle dimissioni alla reinstatement, i numeri e le date",
        titolo_post="Nvidia: la governance in 11 giorni",
        sottotitolo_post="Dalle dimissioni alla reinstatement di Huang: la cronologia e i numeri di una settimana turbolenta.",
        closing_title="Una reversal in 11 giorni: cosa resta della governance?",
        closing_body="I numeri raccontano quanto in fretta una decisione definitiva possa essere ribaltata sotto pressione.",
        news="Nvidia reinstalla Jensen Huang come CEO 11 giorni dopo averlo escluso pubblicamente, poi affronta il Congresso (23-29/11)",
        news_url="https://www.aljazeera.com/economy/2026/11/23/nvidia-board-reinstates-jensen-huang-as-ceo",
        hook="In appena 11 giorni, Nvidia è passata dalle dimissioni del suo CEO a un comunicato che ne escludeva il ritorno, fino alla sua reinstatement effettiva. Ecco la cronologia, numero per numero.",
        points=[
            "12 novembre — le dimissioni immediate di Jensen Huang da Presidente e CEO di Nvidia.",
            "Fino al 30% — il calo del titolo Nvidia nei giorni immediatamente successivi alle dimissioni.",
            "17 novembre — il giorno in cui il presidente del board esclude pubblicamente il suo ritorno.",
            "23 novembre — il giorno della reinstatement effettiva di Huang, con effetto immediato.",
            "33% — l'aumento del titolo Nvidia in apertura di mercato il giorno del ritorno.",
            "3 — le audizioni al Congresso USA che Huang affronta tra l'1 e il 3 dicembre.",
        ],
        punti_post=[
            "12/11 — dimissioni immediate di Jensen Huang da CEO.",
            "Fino al -30% — il titolo nei giorni dopo le dimissioni.",
            "17/11 — il board esclude pubblicamente il suo ritorno.",
            "23/11 — Huang reinstallato con effetto immediato.",
            "+33% — il titolo in apertura il giorno del ritorno.",
            "3 — le audizioni al Congresso tra l'1 e il 3 dicembre.",
        ],
        closing="Una settimana che ha mostrato quanto in fretta una decisione di governance dichiarata definitiva possa essere ribaltata sotto pressione — e quanto, da qui in avanti, quella decisione sia diventata anche una questione politica, non solo aziendale.",
        cta="La tua azienda ha un processo di governance che reggerebbe a un dietrofront pubblico in meno di due settimane? 👇",
        hashtags="#Nvidia #Governance #IntelligenzaArtificiale #Leadership #B2B",
        carousel_note="Idea di riserva: gli asset non vengono generati salvo attivazione.",
    ),
    dict(
        badge="Riserva",
        day="Banca contenuti (settimana corrente o successiva)",
        format="Riflessione di chiusura settimana / lista community",
        title="5 cose che questa settimana ci dice su fiducia, governance e AI (e su chi risponde quando qualcosa va storto)",
        news="Sintesi dei trend della settimana 23-30 novembre 2026",
        news_url="https://www.aljazeera.com/economy/2026/11/23/nvidia-board-reinstates-jensen-huang-as-ceo",
        hook="Chiudiamo la settimana con quello che ci portiamo a casa dalle notizie degli ultimi giorni.",
        points=[
            "Nvidia ha ribaltato in 11 giorni una decisione di governance dichiarata definitiva, e la vicenda è diventata politica: Huang testimonia al Congresso tra l'1 e il 3 dicembre.",
            "Virginia e Oregon hanno fatto causa a SpaceX per i contenuti sessualizzati generati da Grok nonostante i filtri di sicurezza dichiarati: la seconda causa in due settimane sulla sicurezza dei chatbot conversazionali.",
            "SAP valuta di tagliare almeno 10.000 posti di lavoro in una ristrutturazione legata all'AI, la seconda in meno di tre anni per il principale fornitore ERP enterprise in Europa.",
            "Amazon e Meta negoziano la riapertura dell'agente di shopping Muse, dopo che Amazon lo aveva bloccato per proteggere i propri ricavi pubblicitari: la tensione tra agenti AI e modelli di business basati sulla pubblicità è reale, non teorica.",
            "Il filo comune: nonostante l'hype, gli agenti AI hanno gestito solo lo 0,4% delle transazioni e-commerce del Black Friday — un promemoria che la fiducia dichiarata, nell'AI come nella governance aziendale, conta meno di quella verificata sui numeri.",
        ],
        closing="Una settimana che ha raccontato, da angolazioni diverse, la stessa domanda: con l'AI che entra nella governance, nei contenuti pubblici e negli acquisti quotidiani, la differenza non la fa più chi dichiara di avere tutto sotto controllo, ma chi lo dimostra con i fatti.",
        cta="Qual è la notizia di questa settimana che ti ha fatto riflettere di più? 👇",
        hashtags="#AINews #WeeklyRecap #Tech #Governance #B2B",
        carousel_note="Idea di riserva: gli asset non vengono generati salvo attivazione.",
    ),
]

# ---------------------------------------------------------------------------
# SUGGERIMENTI DI PUBBLICAZIONE
# ---------------------------------------------------------------------------
publishing = [
    dict(
        day="Lunedì 30/11",
        time="08:00",
        format="Thought leadership",
        reason="Apertura settimana, finestra mattutina 7:30-9:30: massimo traffico professionale, ideale per un post di respiro ampio che dà il tono alla settimana senza chiedere nulla.",
    ),
    dict(
        day="Martedì 1/12",
        time="12:15",
        format="Mito da sfatare (filtri di sicurezza dichiarati non bastano — caso Grok)",
        reason="Finestra pausa pranzo 12:00-13:00, giorno a massimo traffico B2B. Formato diretto e polarizzante, pensato per generare commenti più che reach — apre il filo fiducia/verifica che attraversa il resto della settimana.",
    ),
    dict(
        day="Mercoledì 2/12",
        time="08:30",
        format="Mito da sfatare (l'hype sugli agenti di shopping smentito dal Black Friday)",
        reason="Finestra mattutina, per dare risalto a un dato contro-intuitivo quando l'attenzione è più alta; varia l'orario rispetto al mito di martedì per non ripetere lo stesso slot due giorni di fila.",
    ),
    dict(
        day="Giovedì 3/12",
        time="08:00",
        format="Esperienza diretta (verifica dei filtri di moderazione dei fornitori AI del team)",
        reason="Segue narrativamente il mito di martedì, nella finestra mattutina. Reach tipicamente più basso di un carosello, ma è il formato che storicamente genera più commenti e messaggi diretti da decision maker — va mantenuto in calendario anche se il reach atteso è minore.",
    ),
    dict(
        day="Venerdì 4/12",
        time="12:15",
        format="Divulgativo (Datapizza style — cosa sono i guardrail AI)",
        reason="Pausa pranzo di chiusura settimana, quando i decision maker scorrono il feed con più calma; nessuna CTA commerciale, chiude l'arco narrativo su fiducia e verifica aperto martedì.",
    ),
    dict(
        day="Da programmare",
        time="—",
        format="Riserva — Carosello dati sulla cronologia Nvidia",
        reason="Banca contenuti: l'unico trend della settimana con una sequenza di cifre e date sufficiente per un carosello — utile se la settimana ha margine per un sesto post, o come approfondimento se le audizioni al Congresso producono nuovi sviluppi.",
    ),
    dict(
        day="Da programmare",
        time="—",
        format="Riserva — Riflessione di chiusura",
        reason="Chiude l'arco della settimana. Utile nel weekend se il traffico lo giustifica, o come richiamo della settimana successiva.",
    ),
]

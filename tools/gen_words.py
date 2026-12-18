#!/usr/bin/env python3
"""Genera words.js da un elenco compatto. Riga: Parola A/Parola B  (asterisco finale = livello medio)."""
import json, sys, unicodedata

CATS = [
 ("cibo", "🍝", "Cibo", """
Pizza/Focaccia
Pasta/Riso
Spaghetti/Tagliatelle
Lasagne/Cannelloni
Gnocchi/Ravioli
Pane/Grissini
Latte/Yogurt
Formaggio/Mozzarella
Prosciutto/Salame
Uovo/Frittata
Pollo/Tacchino
Bistecca/Hamburger
Salsiccia/Wurstel
Tonno/Salmone
Patatine/Popcorn
Mela/Pera
Arancia/Mandarino
Limone/Pompelmo*
Fragola/Ciliegia
Banana/Ananas
Pesca/Albicocca
Pomodoro/Peperone
Carota/Zucchina
Cipolla/Aglio
Insalata/Spinaci
Patata/Zucca
Fagioli/Lenticchie
Torta/Crostata
Biscotto/Cracker
Cioccolato/Caramella
Miele/Marmellata
Zucchero/Sale
Olio/Aceto
Caffè/Tè
Cappuccino/Cioccolata calda
Acqua/Succo di frutta
Vino/Birra
Cornetto/Ciambella
Panino/Toast
Tramezzino/Piadina
Risotto/Polenta
Cotoletta/Polpetta
Budino/Tiramisù
Noce/Nocciola
Mandorla/Pistacchio
Pesto/Ragù
Gomma da masticare/Lecca-lecca
Basilico/Prezzemolo
Rosmarino/Salvia*
Cannella/Vaniglia*
"""),
 ("animali", "🐾", "Animali", """
Gatto/Tigre
Cane/Lupo
Leone/Leopardo
Cavallo/Asino
Mucca/Toro
Pecora/Capra
Maiale/Cinghiale
Gallina/Anatra
Coniglio/Lepre
Topo/Criceto
Orso/Panda
Elefante/Rinoceronte
Giraffa/Zebra
Scimmia/Gorilla
Canguro/Koala
Aquila/Falco
Gufo/Civetta
Piccione/Gabbiano
Pappagallo/Canarino
Pinguino/Foca
Delfino/Balena
Squalo/Orca
Polpo/Calamaro
Granchio/Gambero
Tartaruga/Lumaca
Rana/Rospo
Serpente/Lucertola
Ape/Vespa
Mosca/Zanzara
Farfalla/Libellula
Formica/Scarafaggio
Ragno/Scorpione
Struzzo/Fenicottero
Dinosauro/Drago
Unicorno/Pony
Medusa/Stella marina
Volpe/Procione*
Cervo/Alce*
Coccodrillo/Iguana*
Riccio/Istrice*
"""),
 ("casa", "🏠", "Casa", """
Forchetta/Cucchiaio
Coltello/Forbici
Piatto/Scodella
Bicchiere/Tazza
Pentola/Padella
Tovaglia/Tovagliolo
Frigorifero/Congelatore
Forno/Microonde
Lavatrice/Lavastoviglie
Letto/Divano
Sedia/Sgabello
Tavolo/Scrivania
Cuscino/Materasso
Coperta/Lenzuolo
Lampada/Candela
Porta/Finestra
Chiave/Lucchetto
Specchio/Quadro
Tappeto/Zerbino
Tenda/Persiana
Doccia/Vasca da bagno
Lavandino/Rubinetto
Sapone/Shampoo
Spazzolino/Pettine
Asciugamano/Accappatoio
Scopa/Aspirapolvere
Ferro da stiro/Asciugacapelli
Orologio/Sveglia
Scala/Ascensore
Balcone/Terrazzo
Giardino/Orto
Camino/Stufa
Termosifone/Condizionatore
Cantina/Soffitta
Campanello/Citofono
Martello/Cacciavite
Trapano/Sega
Moka/Teiera
Tostapane/Frullatore
Culla/Passeggino
Carta igienica/Fazzoletto
Cestino/Pattumiera
Dentifricio/Collutorio*
Apriscatole/Cavatappi*
"""),
 ("estate", "🏖️", "Estate e mare", """
Spiaggia/Piscina
Ombrellone/Cabina
Sdraio/Lettino
Sabbia/Sassi
Castello di sabbia/Pupazzo di neve
Infradito/Sandali
Occhiali da sole/Occhialini
Salvagente/Braccioli
Materassino/Canotto
Pedalò/Canoa
Tuffo/Capriola
Scoglio/Isola
Bagnino/Sub
Anguria/Melone
Gelato/Ghiacciolo
Granita/Frappè
Ventilatore/Ventaglio
Abbronzatura/Scottatura
Vacanza/Gita
Campeggio/Villaggio turistico
Tramonto/Alba
Amaca/Altalena
Aquilone/Frisbee
Lucciola/Cicala
Pinne/Boccaglio
Crema solare/Doposole*
Onda/Marea*
"""),
 ("natale", "🎄", "Natale", """
Babbo Natale/Befana
Albero di Natale/Presepe
Pandoro/Panettone
Renna/Elfo
Slitta/Bob
Regalo/Pacco
Stella cometa/Stella cadente
Neve/Ghiaccio
Calza/Sacco
Carbone/Legna
Tombola/Lotteria
Lucine/Ghirlanda
Pallina/Fiocco
Cenone/Pranzo
Capodanno/Epifania
Lettera/Cartolina
Campana/Campanella
Brindisi/Auguri
Torrone/Croccante*
Vischio/Agrifoglio*
Zampogna/Cornamusa*
Spumante/Prosecco*
"""),
 ("sport", "⚽", "Sport", """
Calcio/Calcetto
Pallavolo/Beach volley
Tennis/Ping pong
Nuoto/Pallanuoto
Corsa/Maratona
Sci/Snowboard
Boxe/Karate
Golf/Minigolf
Ginnastica/Danza
Scherma/Tiro con l'arco
Portiere/Arbitro
Stadio/Palestra
Gol/Canestro
Rigore/Punizione
Medaglia/Coppa
Tifoso/Spettatore
Partita/Allenamento
Salto in alto/Salto in lungo
Bowling/Biliardo
Freccette/Calcio balilla
Trampolino/Scivolo
Pallone/Palloncino
Basket/Pallamano*
Padel/Badminton*
Rugby/Football americano*
Arrampicata/Alpinismo*
"""),
 ("mezzi", "🚗", "Mezzi", """
Treno/Autobus
Automobile/Taxi
Moto/Scooter
Bicicletta/Triciclo
Camion/Furgone
Aereo/Elicottero
Nave/Traghetto
Barca a vela/Motoscafo
Metropolitana/Tram
Ambulanza/Camion dei pompieri
Trattore/Ruspa
Razzo/Astronave
Funivia/Seggiovia
Camper/Roulotte
Skateboard/Monopattino
Semaforo/Cartello stradale
Strada/Autostrada
Ponte/Galleria
Parcheggio/Garage
Stazione/Aeroporto
Biglietto/Abbonamento
Patente/Passaporto
Motore/Batteria
Marciapiede/Strisce pedonali
Mongolfiera/Dirigibile*
Benzina/Gasolio*
"""),
 ("mestieri", "👷", "Mestieri", """
Medico/Infermiere
Maestro/Professore
Poliziotto/Carabiniere
Pompiere/Vigile urbano
Cuoco/Pizzaiolo
Cameriere/Barista
Panettiere/Pasticciere
Contadino/Giardiniere
Muratore/Imbianchino
Idraulico/Elettricista
Falegname/Fabbro
Parrucchiere/Barbiere
Pilota/Astronauta
Postino/Corriere
Avvocato/Giudice
Giornalista/Scrittore
Fotografo/Regista
Attore/Comico
Cantante/Ballerino
Pittore/Scultore
Pescatore/Marinaio
Scienziato/Inventore
Prete/Suora
Clown/Prestigiatore
Detective/Spia
Dentista/Oculista*
Meccanico/Gommista*
Architetto/Ingegnere*
"""),
 ("luoghi", "🏙️", "Luoghi", """
Città/Paese
Villa/Castello
Chiesa/Campanile
Ospedale/Farmacia
Supermercato/Mercato
Negozio/Centro commerciale
Ristorante/Pizzeria
Bar/Pasticceria
Cinema/Teatro
Museo/Mostra
Biblioteca/Libreria
Parco giochi/Luna park
Zoo/Acquario
Fontana/Pozzo
Albergo/Agriturismo
Fattoria/Stalla
Montagna/Collina
Foresta/Giungla
Grotta/Tunnel
Discoteca/Sala giochi
Spogliatoio/Camerino
Fabbrica/Cantiere
Deserto/Savana*
Vulcano/Geyser*
Cascata/Sorgente*
Terme/Sauna*
"""),
 ("scuola", "🎒", "Scuola", """
Matita/Penna
Pennarello/Evidenziatore
Gomma/Temperino
Quaderno/Diario
Libro/Fumetto
Zaino/Astuccio
Righello/Compasso
Lavagna/Cartellone
Banco/Cattedra
Colla/Nastro adesivo
Compito/Verifica
Voto/Pagella
Ricreazione/Merenda
Matematica/Geometria
Storia/Geografia
Mappamondo/Cartina
Dizionario/Enciclopedia
Addizione/Moltiplicazione
Scuola/Asilo
Tema/Riassunto
Poesia/Filastrocca
Calcolatrice/Abaco*
Preside/Supplente*
Università/Liceo*
"""),
 ("vestiti", "👕", "Vestiti", """
Maglietta/Camicia
Maglione/Felpa
Giacca/Cappotto
Pantaloni/Jeans
Gonna/Vestito
Scarpe/Stivali
Ciabatte/Pantofole
Cappello/Berretto
Cintura/Bretelle
Cravatta/Papillon
Occhiali/Lenti a contatto
Collana/Braccialetto
Anello/Orecchino
Borsa/Marsupio
Pigiama/Vestaglia
Ombrello/Impermeabile
Bottone/Cerniera
Tuta/Divisa
Guanti/Sciarpa
Costume da bagno/Muta
Pantaloncini/Bermuda*
Calzini/Collant*
Scarponi/Doposci*
Mantello/Poncho*
"""),
 ("feste", "🎉", "Feste", """
Compleanno/Onomastico
Matrimonio/Battesimo
Carnevale/Halloween
Coriandoli/Stelle filanti
Maschera/Trucco
Bomboniera/Confetti
Fuochi d'artificio/Petardi
Musica/Canzone
Karaoke/Concerto
Grigliata/Picnic
Sorpresa/Scherzo
Uovo di Pasqua/Colomba
Giostra/Ruota panoramica
Zucchero filato/Frittella
Bacio/Abbraccio
Risata/Sorriso
Applauso/Fischio
Nascondino/Acchiapparella
Mosca cieca/Ruba bandiera
Tiro alla fune/Corsa coi sacchi
Barzelletta/Scioglilingua
Pasqua/Pasquetta*
"""),
 ("puglia", "🍕", "Puglia e Sud", """
Orecchiette/Cavatelli
Taralli/Friselle
Panzerotto/Calzone
Burrata/Stracciatella
Cime di rapa/Cicoria
Trullo/Masseria
Pasticciotto/Cannolo
Pizzica/Tarantella
Lungomare/Centro storico
Luminarie/Bancarelle
Cozza/Vongola
Fico/Fico d'India
Caciocavallo/Scamorza
Arancino/Supplì
Limoncello/Amaro
Pettole/Cartellate
Zeppola/Bignè
Tamburello/Nacchere
Banda/Orchestra
Pineta/Uliveto
Ricci di mare/Ostriche
Scirocco/Tramontana*
Parmigiana/Tiella*
Sgagliozze/Popizze*
"""),
 ("natura", "🌳", "Natura e meteo", """
Sole/Luna
Stella/Pianeta
Nuvola/Nebbia
Pioggia/Grandine
Tuono/Fulmine
Lago/Fiume
Mare/Oceano
Rosa/Tulipano
Margherita/Girasole
Pino/Quercia
Palma/Cactus
Fuoco/Fumo
Giorno/Notte
Estate/Primavera
Autunno/Inverno
Prato/Campo
Pozzanghera/Stagno
Oro/Argento
Diamante/Cristallo
Nido/Tana
Piuma/Pelliccia
Fiore/Foglia
Vento/Uragano*
Arcobaleno/Aurora*
Terremoto/Valanga*
Ghiacciaio/Iceberg*
"""),
 ("corpo", "🧍", "Corpo", """
Mano/Piede
Braccio/Gamba
Ginocchio/Gomito
Testa/Collo
Occhio/Orecchio
Naso/Bocca
Dente/Lingua
Capelli/Barba
Baffi/Sopracciglia
Schiena/Pancia
Cuore/Polmone
Osso/Muscolo
Febbre/Raffreddore
Tosse/Starnuto
Cerotto/Benda
Sbadiglio/Singhiozzo
Solletico/Pizzicotto
Treccia/Coda di cavallo
"""),
 ("tech", "📱", "Tecnologia", """
Telefono/Tablet
Tastiera/Mouse
Televisore/Radio
Telecomando/Joystick
Cuffie/Auricolari
Microfono/Megafono
Macchina fotografica/Videocamera
Foto/Video
Messaggio/Email
Chiamata/Videochiamata
Schermo/Proiettore
Videogioco/Cartone animato
Film/Serie TV
Binocolo/Telescopio
Robot/Alieno
Computer/Console*
Internet/Wi-Fi*
"""),
 ("giochi", "🎲", "Giochi e musica", """
Chitarra/Violino
Pianoforte/Organo
Flauto/Tromba
Scacchi/Dama
Carte/Dadi
Puzzle/Costruzioni
Bambola/Peluche
Trottola/Yo-yo
Tris/Battaglia navale
Burattino/Marionetta
Fiaba/Leggenda
Falò/Barbecue
Re/Principe
Regina/Principessa
Mago/Strega
Fata/Sirena
Pirata/Cavaliere
Vampiro/Fantasma
Zombie/Mummia
Supereroe/Ninja
Nonno/Zio
Bambino/Neonato
Tamburo/Xilofono*
Cruciverba/Sudoku*
Romanzo/Giallo*
Tesoro/Forziere*
"""),
 ("azioni", "🏃", "Azioni di tutti i giorni", """
Mangiare/Bere
Correre/Camminare
Saltare/Ballare
Cantare/Fischiare
Leggere/Scrivere
Cucinare/Apparecchiare
Lavare/Asciugare
Ridere/Piangere
Parlare/Urlare
Nuotare/Galleggiare
Guidare/Pedalare
Comprare/Vendere
Aprire/Chiudere
Salire/Scendere
Lanciare/Calciare
Vincere/Pareggiare
Cercare/Trovare
Tagliare/Strappare
Costruire/Riparare
Accendere/Spegnere
Annaffiare/Seminare
Pescare/Cacciare
Russare/Sbadigliare
Fotografare/Filmare
Applaudire/Salutare
Volare/Planare*
Telefonare/Chattare*
Pettinarsi/Radersi*
Cucire/Rammendare*
Abbronzarsi/Sudare*
"""),
]

ART = ("il ", "lo ", "la ", "i ", "gli ", "le ", "un ", "uno ", "una ", "l'", "un'")
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    for a in ART:
        if s.startswith(a): s = s[len(a):]; break
    return "".join(c for c in s if c.isalnum())

def lev(a, b):
    p = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        c = [i]
        for j, cb in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (ca != cb)))
        p = c
    return p[-1]

pairs, seen, problems = [], {}, []
for cid, emo, name, block in CATS:
    for line in block.strip().splitlines():
        line = line.strip()
        lvl = 2 if line.endswith("*") else 1
        a, b = [x.strip() for x in line.rstrip("*").split("/")]
        for w in (a, b):
            k = norm(w)
            if k in seen: problems.append(f"DOPPIONE: {w} ({cid}) già in {seen[k]}")
            seen[k] = f"{cid}: {line}"
            if len(w) > 22: problems.append(f"LUNGA: {w}")
        if lev(norm(a), norm(b)) <= 1: problems.append(f"TROPPO SIMILI: {a}/{b}")
        pairs.append((a, b, cid, lvl))

from collections import Counter
cnt = Counter(p[2] for p in pairs); easy = sum(1 for p in pairs if p[3] == 1)
print("coppie", len(pairs), "parole", len(seen), "facili", easy, dict(cnt), file=sys.stderr)
for p in problems: print(p, file=sys.stderr)
if problems or len(pairs) != 500 or len(seen) != 1000:
    sys.exit(1)

out = ["""/* MR. SVALE — il dizionario: 500 coppie, 1000 parole facili.
   Per modificarlo basta cambiare le righe qui sotto.
   Ogni riga è una coppia:  ["Parola A", "Parola B", "categoria", livello]
     · le due parole devono essere simili ma non uguali (una va ai civili, l'altra agli infiltrati, a caso)
     · categoria = uno degli "id" elencati in MRSVALE_CATEGORIES
     · livello: 1 = facile, 2 = media (le medie escono solo togliendo "Solo facili")
   Ogni parola deve comparire una volta sola in tutto il file. */
window.MRSVALE_CATEGORIES = ["""]
for cid, emo, name, _ in CATS:
    out.append(f'  {{id: {json.dumps(cid)}, emoji: {json.dumps(emo, ensure_ascii=False)}, name: {json.dumps(name, ensure_ascii=False)}}},')
out.append("];\n\nwindow.MRSVALE_PAIRS = [")
cur = None
for a, b, cid, lvl in pairs:
    if cid != cur:
        cur = cid; c = next(x for x in CATS if x[0] == cid)
        out.append(f"\n  /* {c[1]} {c[2]} */")
    out.append(f"  [{json.dumps(a, ensure_ascii=False)}, {json.dumps(b, ensure_ascii=False)}, {json.dumps(cid)}, {lvl}],")
out.append("];\n")
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out))
print("scritto", sys.argv[1], file=sys.stderr)

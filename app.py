from flask import Flask, render_template
import os

app = Flask(__name__)


# ── Dati vini ──────────────────────────────────────────────────────────────────
# Struttura: categoria → produttore → lista vini
WINES = {
    "bollicine": {
        "label": "Bollicine / Sparkling",
        "icon": "✨",
        "producers": {
            "bosio": {
                "name": "Bosio",
                "wines": [
                    {"name": "Nature Millesimato 2021", "appellation": "Franciacorta DOCG", "year": "2021", "price": "€ 65,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Rosé 2021",               "appellation": "Franciacorta DOCG", "year": "2021", "price": "€ 80,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "cantine-coppola": {
                "name": "Cantine Coppola",
                "wines": [
                    {"name": "Dosaggio Zero '72' 2017", "appellation": "Salento", "year": "2017", "price": "€ 155,00", "grapes": "Negroamaro", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "d-arapri": {
                "name": "D'Arapri",
                "wines": [
                    {"name": "Riserva Nobile 2019", "appellation": "San Severo", "year": "2019", "price": "€ 60,00", "grapes": "Bombino Bianco", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "enrico-gatti": {
                "name": "Enrico Gatti",
                "wines": [
                    {"name": "Brut Nature Blanc de Noirs 2021", "appellation": "Franciacorta DOCG", "year": "2021", "price": "€ 95,00", "grapes": "Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "ferrari": {
                "name": "Ferrari",
                "wines": [
                    {"name": "Giulio Ferrari Riserva del Fondatore 2005", "appellation": "Trento DOC – Extra Brut", "year": "2005", "price": "€ 460,00", "grapes": "Chardonnay", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "firriato": {
                "name": "Firriato",
                "wines": [
                    {"name": "Gaudensius – Blanc de Blancs S.A.", "appellation": "Etna DOC", "year": "S.A.", "price": "€ 70,00", "grapes": "Carricante", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "giovanni-aiello": {
                "name": "Giovanni Aiello",
                "wines": [
                    {"name": "Chakra Blu 2024", "appellation": "Valle d'Itria IGT", "year": "2024", "price": "€ 45,00", "grapes": "Verdeca", "volume": "750 ml", "abv": "11.5% vol."},
                ],
            },
            "berlucchi": {
                "name": "Guido Berlucchi",
                "wines": [
                    {"name": "61 Nature 2017",                    "appellation": "Franciacorta DOCG", "year": "2017", "price": "€ 70,00",  "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "61 Nature Rosé 2017",               "appellation": "Franciacorta DOCG", "year": "2017", "price": "€ 95,00",  "grapes": "Pinot Noir",             "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Palazzo Lana Extreme Riserva 2013", "appellation": "Franciacorta DOCG", "year": "2013", "price": "€ 120,00", "grapes": "Pinot Noir",             "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "il-pendio": {
                "name": "Il Pendio",
                "wines": [
                    {"name": "Il Contestatore S.A. Pas Dosé",  "appellation": "Curtefranca DOC – VSQ Metodo Classico", "year": "S.A.", "price": "€ 100,00", "grapes": "Chardonnay",                            "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "La Selossata 2006 Brut Nature",  "appellation": "Curtefranca DOC – VSQ Metodo Classico", "year": "2006", "price": "€ 350,00", "grapes": "Chardonnay",                            "volume": "750 ml", "abv": "13% vol."},
                    {"name": "Trait d'Union 2014 Pas Dosé",    "appellation": "Curtefranca DOC – VSQ Metodo Classico", "year": "2014", "price": "€ 95,00",  "grapes": "Chardonnay, Pinot Bianco, Pinot Noir", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "kettmeir": {
                "name": "Kettmeir",
                "wines": [
                    {"name": "Athesis Metodo Classico Brut Rosé 2021", "appellation": "Alto Adige DOC", "year": "2021", "price": "€ 75,00", "grapes": "Pinot Noir",                            "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Athesis Pinot Bianco 2021",              "appellation": "Alto Adige DOC", "year": "2021", "price": "€ 70,00", "grapes": "Chardonnay, Pinot Bianco, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Vigna Maso Reiner 2017",                 "appellation": "Alto Adige DOC", "year": "2017", "price": "€ 60,00", "grapes": "Pinot Noir",                            "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "la-sibilla": {
                "name": "La Sibilla",
                "wines": [
                    {"name": "Paloma S.A.", "appellation": "Campi Flegrei", "year": "S.A.", "price": "€ 50,00", "grapes": "Piedirosso (Pèr é Palumm)", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "leonardo-pallotta": {
                "name": "Leonardo Pallotta",
                "wines": [
                    {"name": "Magia Rosé 2022 Brut", "appellation": "Rosé Daunia IGP", "year": "2022", "price": "€ 100,00", "grapes": "Nero di Troia", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "masseria-nel-sole": {
                "name": "Masseria nel Sole",
                "wines": [
                    {"name": "Pas Dosé Millesimato 2012", "appellation": "Lucera, Daunia – VSQ Metodo Classico", "year": "2012", "price": "€ 105,00", "grapes": "Falanghina, Bombino", "volume": "750 ml", "abv": "12% vol."},
                    {"name": "Pas Dosé Millesimato 2018", "appellation": "Lucera, Daunia – VSQ Metodo Classico", "year": "2018", "price": "€ 70,00",  "grapes": "Falanghina, Bombino", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "mavu": {
                "name": "Mavù",
                "wines": [
                    {"name": "Mavù Pas Dosè Maresco 2023", "appellation": "Puglia IGP", "year": "2023", "price": "€ 55,00", "grapes": "Maresco", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "microbio-bollicine": {
                "name": "Microbio",
                "wines": [
                    {"name": "Circustancial 2019", "appellation": "Castiglia e León", "year": "2019", "price": "€ 70,00", "grapes": "Verdejo", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "nicola-gatta": {
                "name": "Nicola Gatta",
                "wines": [
                    {"name": "Arcano Riserva 180 Lune S.A. Nature", "appellation": "Lombardia – Nature", "year": "S.A.", "price": "€ 310,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "pierfabio-mastronardi-bollicine": {
                "name": "Pierfabio Mastronardi Vignaiolo",
                "wines": [
                    {"name": "VDB23 S.A.", "appellation": "Puglia IGT", "year": "S.A.", "price": "€ 60,00", "grapes": "Verdeca", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "quantum-winery": {
                "name": "Quantum Winery",
                "wines": [
                    {"name": "Schrödingers Katze Vol.5",   "appellation": "Weinviertel", "year": "S.A.", "price": "€ 70,00", "grapes": "Gemischter Satz Weiss", "volume": "750 ml", "abv": "9% vol."},
                    {"name": "Spitting on Wittgenstein 2019", "appellation": "Weinviertel", "year": "2019", "price": "€ 70,00", "grapes": "Riesling",             "volume": "750 ml", "abv": "10.5% vol."},
                ],
            },
            "rosa-del-golfo": {
                "name": "Rosa del Golfo",
                "wines": [
                    {"name": "Bolina Brut",   "appellation": "Rosato del Salento IGT", "year": "S.A.", "price": "€ 55,00", "grapes": "Chardonnay, Verdeca",    "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Brut Rosé S.A.", "appellation": "Rosato del Salento IGT", "year": "S.A.", "price": "€ 55,00", "grapes": "Chardonnay, Negroamaro", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "villa-rinaldi": {
                "name": "Villa Rinaldi",
                "wines": [
                    {"name": "Imperiale 2007 Brut",               "appellation": "Veneto – VSQ Metodo Classico", "year": "2007", "price": "€ 50,00",  "grapes": "Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Rinaldi Suprême R.D. 2003 Extra Brut", "appellation": "Veneto – VSQ Metodo Classico", "year": "2003", "price": "€ 100,00", "grapes": "Pinot Noir", "volume": "750 ml", "abv": "13% vol."},
                    {"name": "Rosé di Barricaia 2004",            "appellation": "Veneto – VSQ Metodo Classico", "year": "2004", "price": "€ 80,00",  "grapes": "Pinot Noir", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
        },
    },

    "champagne": {
        "label": "Champagne",
        "icon": "🍾",
        "producers": {
            "benoit-lahaye": {
                "name": "Benoît Lahaye",
                "wines": [
                    {"name": "Violaine 2017", "appellation": "Montagne de Reims – Brut Nature", "year": "2017", "price": "€ 255,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "bruno-paillard": {
                "name": "Bruno Paillard",
                "wines": [
                    {"name": "Dosage Zéro S.A.",                    "appellation": "Montagne de Reims – Pas Dosé", "year": "S.A.", "price": "€ 180,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12% vol."},
                    {"name": "Extra Brut Rosé Première Cuvée S.A.", "appellation": "Montagne de Reims",           "year": "S.A.", "price": "€ 200,00", "grapes": "Chardonnay, Pinot Noir",          "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "denis-salomon": {
                "name": "Denis Salomon",
                "wines": [
                    {"name": "Le Clos Barret 7 Cépages 2017",         "appellation": "Vallée de la Marne – Brut Nature", "year": "2017", "price": "€ 420,00", "grapes": "Chardonnay, Pinot Bianco, Pinot Noir, Pinot Grigio, Meunier, Petit Meslier, Arbane", "volume": "750 ml", "abv": "12% vol."},
                    {"name": "Marot L'Echelle 2016",                   "appellation": "Vallée de la Marne",               "year": "2016", "price": "€ 140,00", "grapes": "Pinot Noir",                                                                          "volume": "750 ml", "abv": "12% vol."},
                    {"name": "Histoires de Famille Récolte 2023 E. Brut", "appellation": "Vallée de la Marne",            "year": "2023", "price": "€ 105,00", "grapes": "Pinot Meunier",                                                                       "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "diebolt-vallois": {
                "name": "Diebolt-Vallois",
                "wines": [
                    {"name": "Blanc de Blancs S.A.", "appellation": "Côte des Blancs – Brut", "year": "S.A.", "price": "€ 125,00", "grapes": "Chardonnay", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "dom-perignon": {
                "name": "Dom Pérignon",
                "wines": [
                    {"name": "Dom Pérignon 2008",           "appellation": "Vallée de la Marne",        "year": "2008", "price": "€ 380,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Dom Pérignon 2015",           "appellation": "Vallée de la Marne",        "year": "2015", "price": "€ 410,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Legacy Edition Vintage 2008", "appellation": "Vallée de la Marne – Brut", "year": "2008", "price": "€ 650,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Rosé Vintage 2004",           "appellation": "Vallée de la Marne – Brut", "year": "2004", "price": "€ 770,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "fleury": {
                "name": "Fleury",
                "wines": [
                    {"name": "Variation 2015", "appellation": "Côte des Bar – Brut Nature", "year": "2015", "price": "€ 300,00", "grapes": "Pinot Grigio", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "gamet": {
                "name": "Gamet",
                "wines": [
                    {"name": "Caractères S.A.", "appellation": "Vallée de la Marne – Extra Brut", "year": "S.A.", "price": "€ 180,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "jacquesson": {
                "name": "Jacquesson",
                "wines": [
                    {"name": "Avize Champ Caïn Dégorgement Tardif 2002", "appellation": "Vallée de la Marne – Extra Brut", "year": "2002", "price": "€ 650,00", "grapes": "Chardonnay",                       "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Cuvée Nº746 Grand Vin S.A.",               "appellation": "Vallée de la Marne – Extra Brut", "year": "S.A.", "price": "€ 200,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "jean-baptiste-geoffroy": {
                "name": "Jean Baptiste Geoffroy",
                "wines": [
                    {"name": "Blanc de Rosé S.A.",              "appellation": "Vallée de la Marne",        "year": "S.A.", "price": "€ 250,00", "grapes": "Chardonnay, Pinot Noir",          "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Pureté Brut Nature S.A.",         "appellation": "Vallée de la Marne",        "year": "S.A.", "price": "€ 100,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Terre-Cumières Premier Cru 2015", "appellation": "Vallée de la Marne",        "year": "2015", "price": "€ 300,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "jules-brochet": {
                "name": "Jules Brochet",
                "wines": [
                    {"name": "Albane 2017", "appellation": "Montagne de Reims – Brut Nature", "year": "2017", "price": "€ 250,00", "grapes": "Chardonnay", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "krug": {
                "name": "Krug",
                "wines": [
                    {"name": "Grande Cuvée 173ème Édition S.A.", "appellation": "Montagne de Reims – Brut", "year": "S.A.", "price": "€ 420,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "larmandier-bernier": {
                "name": "Larmandier Bernier",
                "wines": [
                    {"name": "Terre de Vertus 2017 Premier Cru", "appellation": "Les Barilles – Brut Nature", "year": "2017", "price": "€ 180,00", "grapes": "Chardonnay", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "louis-roederer": {
                "name": "Louis Roederer",
                "wines": [
                    {"name": "Collection 245 S.A.", "appellation": "Côte des Bar",  "year": "S.A.", "price": "€ 150,00", "grapes": "Chardonnay, Pinot Noir, Pinot Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Cristal 2016",         "appellation": "Côte des Bar",  "year": "2016", "price": "€ 500,00", "grapes": "Chardonnay, Pinot Noir",                "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "maison-drappier": {
                "name": "Maison Drappier",
                "wines": [
                    {"name": "Brut Nature Rosé S.A.",  "appellation": "Côte des Bar", "year": "S.A.", "price": "€ 105,00", "grapes": "Pinot Noir",                       "volume": "750 ml", "abv": "12% vol."},
                    {"name": "Carte d'Or Brut S.A.",   "appellation": "Côte des Bar", "year": "S.A.", "price": "€ 100,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "mandois": {
                "name": "Mandois",
                "wines": [
                    {"name": "Brut Origine S.A.", "appellation": "Vallée de la Marne", "year": "S.A.", "price": "€ 110,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "marguet": {
                "name": "Marguet",
                "wines": [
                    {"name": "Sapience 1er Cru 2007",         "appellation": "Montagne de Reims – Extra Brut", "year": "2007", "price": "€ 500,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Shaman 15 Rosé Grand Cru S.A.", "appellation": "Montagne de Reims – Extra Brut", "year": "S.A.", "price": "€ 165,00", "grapes": "Chardonnay, Pinot Noir",          "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "philippe-gilbert": {
                "name": "Philippe Gilbert",
                "wines": [
                    {"name": "Blanc de Noirs – Cuvée Les Amoureuses S.A.", "appellation": "Vallée de la Marne", "year": "S.A.", "price": "€ 140,00", "grapes": "Pinot Noir",                       "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Cuvée 1er Cru D. Blanche S.A.",              "appellation": "Vallée de la Marne", "year": "S.A.", "price": "€ 140,00", "grapes": "Chardonnay",                       "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Cuvée 1er Cru La Jolie Fillette S.A.",       "appellation": "Vallée de la Marne", "year": "S.A.", "price": "€ 140,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "pierre-paillard": {
                "name": "Pierre Paillard",
                "wines": [
                    {"name": "Bouzy Les Mottelettes Grand Cru 2018",   "appellation": "Montagne de Reims – Extra Brut", "year": "2018", "price": "€ 430,00", "grapes": "Chardonnay",             "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Les Parcelles Bouzy Grand Cru XIX S.A.", "appellation": "Montagne de Reims – Extra Brut", "year": "S.A.", "price": "€ 180,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Ludes Premier Cru 2018",                 "appellation": "Montagne de Reims – Extra Brut", "year": "2018", "price": "€ 430,00", "grapes": "Meunier",               "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Verzenay Grand Cru 2018",                "appellation": "Montagne de Reims – Extra Brut", "year": "2018", "price": "€ 430,00", "grapes": "Pinot Noir",            "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "pol-roger": {
                "name": "Pol Roger",
                "wines": [
                    {"name": "Blanc de Blancs 2016",      "appellation": "Côte des Blancs", "year": "2016", "price": "€ 240,00", "grapes": "Chardonnay", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Sir Winston Churchill 2018", "appellation": "Côte des Blancs", "year": "2018", "price": "€ 650,00", "grapes": "Chardonnay", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "taittinger": {
                "name": "Taittinger",
                "wines": [
                    {"name": "Comtes de Champagne Grands Crus 2007",      "appellation": "Montagne de Reims – Brut", "year": "2007", "price": "€ 420,00", "grapes": "Chardonnay",             "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Comtes de Champagne Grands Crus 2008",      "appellation": "Montagne de Reims – Brut", "year": "2008", "price": "€ 420,00", "grapes": "Chardonnay",             "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Comtes de Champagne Grands Crus Rosé 2007", "appellation": "Montagne de Reims – Brut", "year": "2007", "price": "€ 475,00", "grapes": "Chardonnay, Pinot Noir", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "veuve-clicquot": {
                "name": "Veuve Clicquot",
                "wines": [
                    {"name": "Rosé S.A.", "appellation": "Montagne de Reims – Brut", "year": "S.A.", "price": "€ 90,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "virginie-t": {
                "name": "Virginie T.",
                "wines": [
                    {"name": "Brut Nature Vintage", "appellation": "Montagne de Reims – Brut", "year": "S.A.", "price": "€ 100,00", "grapes": "Chardonnay, Pinot Noir, Meunier", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
        },
    },

    "cremant": {
        "label": "Crémant",
        "icon": "🥂",
        "producers": {
            "domaine-hamelin": {
                "name": "Domaine Hamelin",
                "wines": [
                    {"name": "Crémant de Bourgogne S.A.", "appellation": "Bourgogne AOC", "year": "S.A.", "price": "€ 60,00", "grapes": "Chardonnay, Pinot Nero", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
        },
    },

    "bianchi": {
        "label": "Vini Bianchi / White Wine",
        "icon": "🍋",
        "producers": {
            "agricola-fiorano": {
                "name": "Agricola Fiorano",
                "wines": [
                    {"name": "'Donna Orgilla' Fiorano 2025", "appellation": "Offida DOCG", "year": "2025", "price": "€ 30,00", "grapes": "Pecorino", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "anselmi": {
                "name": "Anselmi",
                "wines": [
                    {"name": "Capitel Croce 2022", "appellation": "Veneto IGT", "year": "2022", "price": "€ 45,00", "grapes": "Garganega", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "antinori": {
                "name": "Antinori",
                "wines": [
                    {"name": "Cervaro della Sala 2023", "appellation": "Umbria IGT", "year": "2023", "price": "€ 75,00", "grapes": "Chardonnay, Grechetto", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "baracco-de-baracho": {
                "name": "Baracco de Baracho",
                "wines": [
                    {"name": "Galatea 2016", "appellation": "Piemonte", "year": "2016", "price": "€ 30,00", "grapes": "Arneis", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "bernard-fouquet": {
                "name": "Bernard Fouquet",
                "wines": [
                    {"name": "Cuvée de Silex – Vouvray 2022", "appellation": "Loira", "year": "2022", "price": "€ 40,00", "grapes": "Chenin Blanc", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "bossanova": {
                "name": "Bossanova",
                "wines": [
                    {"name": "Amphora 2022", "appellation": "Abruzzo IGP", "year": "2022", "price": "€ 55,00", "grapes": "Trebbiano d'Abruzzo", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "campanelli": {
                "name": "Campanelli",
                "wines": [
                    {"name": "Castelli Jesi Classico Superiore 'Palombare'", "appellation": "Umbria DOC", "year": "S.A.", "price": "€ 40,00", "grapes": "Verdicchio", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "cantina-lunae-bosoni": {
                "name": "Cantina Lunae Bosoni",
                "wines": [
                    {"name": "Vermentino Colli di Luni DOC 'Etichetta Nera' 2025", "appellation": "Liguria IGT", "year": "2025", "price": "€ 30,00", "grapes": "Vermentino", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "cavit": {
                "name": "Cavit",
                "wines": [
                    {"name": "Rulendis 2014", "appellation": "Trentino DOC", "year": "2014", "price": "€ 65,00", "grapes": "Pinot Grigio", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "chateau-bas": {
                "name": "Château Bas",
                "wines": [
                    {"name": "Blanc 2024", "appellation": "Provenza", "year": "2024", "price": "€ 45,00", "grapes": "Bourboulenc, Rolle, Ugni Blanc, Clairette Blanche", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "chateau-la-nerthe": {
                "name": "Château La Nerthe",
                "wines": [
                    {"name": "Châteauneuf du Pape 2023", "appellation": "Rhône, Châteauneuf du Pape AOC", "year": "2023", "price": "€ 200,00", "grapes": "Roussanne", "volume": "750 ml", "abv": "14.5% vol."},
                ],
            },
            "clos-du-moulin": {
                "name": "Clos du Moulin aux Moines",
                "wines": [
                    {"name": "Aligoté 2020", "appellation": "Bourgogne Aligoté AOC", "year": "2020", "price": "€ 70,00", "grapes": "Aligoté", "volume": "750 ml", "abv": "11.5% vol."},
                ],
            },
            "di-prisco": {
                "name": "Di Prisco",
                "wines": [
                    {"name": "Fiano di Avellino 2012",         "appellation": "Fiano di Avellino DOCG", "year": "2012", "price": "€ 45,00", "grapes": "Fiano", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Greco di Tufo 'Pietra Rosa' 2011", "appellation": "Greco di Tufo DOCG",    "year": "2011", "price": "€ 45,00", "grapes": "Greco", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "domaine-georges-vernay": {
                "name": "Domaine Georges Vernay",
                "wines": [
                    {"name": "Les Chailles de l'Enfer 2019", "appellation": "Rhône, Condrieu AOC", "year": "2019", "price": "€ 340,00", "grapes": "Viognier", "volume": "750 ml", "abv": "14.5% vol."},
                ],
            },
            "domaine-pattes-loup": {
                "name": "Domaine Pattes Loup Thomas Pico",
                "wines": [
                    {"name": "Chablis Vent d'Ange 2020", "appellation": "Courgis e Preys", "year": "2020", "price": "€ 100,00", "grapes": "Chardonnay", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "domaine-seguinot-bordet": {
                "name": "Domaine Seguinot-Bordet",
                "wines": [
                    {"name": "Chablis Vieilles Vignes 2023", "appellation": "Bourgogne AOC", "year": "2023", "price": "€ 100,00", "grapes": "Chardonnay", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "dr-loosen": {
                "name": "Dr. Loosen",
                "wines": [
                    {"name": "Blue State 2023", "appellation": "Mosella", "year": "2023", "price": "€ 45,00", "grapes": "Riesling", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "famiglia-cotarella": {
                "name": "Famiglia Cotarella",
                "wines": [
                    {"name": "Soente 2018", "appellation": "Lazio IGP", "year": "2018", "price": "€ 30,00", "grapes": "Viognier", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "franz-haas": {
                "name": "Franz Haas",
                "wines": [
                    {"name": "Moscato Giallo 2021", "appellation": "Vigneti delle Dolomiti IGT", "year": "2021", "price": "€ 45,00", "grapes": "Moscato Giallo", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "emidio-pepe": {
                "name": "Emidio Pepe",
                "wines": [
                    {"name": "Trebbiano d'Abruzzo DOC 2021", "appellation": "Abruzzo", "year": "2021", "price": "€ 80,00", "grapes": "Trebbiano", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "gaja": {
                "name": "Gaja",
                "wines": [
                    {"name": "Gaya & Rey 2023", "appellation": "Langhe DOC", "year": "2023", "price": "€ 300,00", "grapes": "Chardonnay", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "giovanni-aiello-bianco": {
                "name": "Giovanni Aiello",
                "wines": [
                    {"name": "Chakra Verde",    "appellation": "Valle d'Itria IGT", "year": "S.A.", "price": "€ 35,00", "grapes": "Verdeca", "volume": "750 ml", "abv": "12.5% vol."},
                    {"name": "Chakra Essenza",  "appellation": "Valle d'Itria IGT", "year": "S.A.", "price": "€ 50,00", "grapes": "Verdeca", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "guido-marsella": {
                "name": "Guido Marsella",
                "wines": [
                    {"name": "Fiano d'Avellino 2022", "appellation": "Campania", "year": "2022", "price": "€ 65,00", "grapes": "Fiano", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "la-sibilla-bianco": {
                "name": "La Sibilla",
                "wines": [
                    {"name": "Cruna de Lago 2021", "appellation": "Campi Flegrei DOC", "year": "2021", "price": "€ 60,00", "grapes": "Falanghina", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "kante": {
                "name": "Kante",
                "wines": [
                    {"name": "Malvasia Kante 2022", "appellation": "Venezia Giulia IGT", "year": "2022", "price": "€ 45,00", "grapes": "Malvasia", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "marisa-cuomo": {
                "name": "Marisa Cuomo",
                "wines": [
                    {"name": "Fiorduva 2015",      "appellation": "Costa d'Amalfi DOC", "year": "2015", "price": "€ 70,00", "grapes": "Ginestra, Ripoli, Fenile",   "volume": "750 ml", "abv": "14% vol."},
                    {"name": "Furore Bianco 2016", "appellation": "Costa d'Amalfi DOC", "year": "2016", "price": "€ 45,00", "grapes": "Falanghina, Biancolella",    "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "masciarelli": {
                "name": "Masciarelli",
                "wines": [
                    {"name": "Marina Cvetic Trebbiano Riserva 2013", "appellation": "Trebbiano d'Abruzzo", "year": "2013", "price": "€ 45,00", "grapes": "Trebbiano d'Abruzzo", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "microbio-bianco": {
                "name": "Microbio",
                "wines": [
                    {"name": "Microbio 2021", "appellation": "Castilla y León", "year": "2021", "price": "€ 45,00", "grapes": "Verdejo", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "morasinsi-bianco": {
                "name": "Morasinsi",
                "wines": [
                    {"name": "Tratturello 2022", "appellation": "Alta Murgia", "year": "2022", "price": "€ 50,00", "grapes": "Moscato Bianco", "volume": "750 ml", "abv": "11% vol."},
                ],
            },
            "ventritrefilari": {
                "name": "Ventritrefilari",
                "wines": [
                    {"name": "Numero Primo Fiano di Avellino 2021", "appellation": "Fiano di Avellino DOCG", "year": "2021", "price": "€ 40,00", "grapes": "Fiano", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "poggio-al-tesoro": {
                "name": "Poggio al Tesoro",
                "wines": [
                    {"name": "Solosole 2015", "appellation": "Bolgheri DOC", "year": "2015", "price": "€ 45,00", "grapes": "Vermentino", "volume": "750 ml", "abv": "14.5% vol."},
                ],
            },
            "quintodecimo-bianco": {
                "name": "Quintodecimo",
                "wines": [
                    {"name": "Via del Campo 2015", "appellation": "Irpinia DOC", "year": "2015", "price": "€ 90,00", "grapes": "Falanghina", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "strasserhof": {
                "name": "Strasserhof",
                "wines": [
                    {"name": "Kerner 2024", "appellation": "Alto Adige DOC", "year": "2024", "price": "€ 45,00", "grapes": "Kerner", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "tenute-dettori": {
                "name": "Tenute Dettori",
                "wines": [
                    {"name": "Badde Nisolosu – Dettori Bianco 2021", "appellation": "Romangia", "year": "2021", "price": "€ 30,00", "grapes": "Vermentino", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "tenuta-di-fessina": {
                "name": "Tenuta di Fessina",
                "wines": [
                    {"name": "Erse 2024", "appellation": "Etna Bianco Superiore DOC", "year": "2024", "price": "€ 40,00", "grapes": "Carricante, Minnella, Catarratto", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "tenuta-san-leonardo": {
                "name": "Tenuta San Leonardo",
                "wines": [
                    {"name": "Riesling 2018", "appellation": "Trentino DOC", "year": "2018", "price": "€ 70,00", "grapes": "Riesling", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "villa-bucci": {
                "name": "Villa Bucci",
                "wines": [
                    {"name": "Bucci 2024", "appellation": "Castelli di Jesi Classico Superiore DOC", "year": "2024", "price": "€ 55,00", "grapes": "Verdicchio", "volume": "750 ml", "abv": ""},
                ],
            },
            "villa-schinosa-bianco": {
                "name": "Villa Schinosa",
                "wines": [
                    {"name": "San Valentino 2024", "appellation": "Puglia IGP", "year": "2024", "price": "€ 60,00", "grapes": "Chardonnay, Fiano", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "zidarich": {
                "name": "Zidarich",
                "wines": [
                    {"name": "Carso Bianco DOC Non Filtrato", "appellation": "Duino Aurisina",        "year": "S.A.", "price": "€ 60,00",  "grapes": "Vitovska", "volume": "750 ml", "abv": "12% vol."},
                    {"name": "Collection 'V' 2016",           "appellation": "Friuli-Venezia Giulia", "year": "2016", "price": "€ 200,00", "grapes": "Vitovska", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
        },
    },

    "rosati": {
        "label": "Rosati / Rosé",
        "icon": "🌸",
        "producers": {
            "cristiano-guttarolo": {
                "name": "Cristiano Guttarolo",
                "wines": [
                    {"name": "Violet", "appellation": "Puglia IGP", "year": "S.A.", "price": "€ 40,00", "grapes": "Primitivo", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "giovanni-aiello-rosato": {
                "name": "Giovanni Aiello",
                "wines": [
                    {"name": "Chakra Rosato 2024", "appellation": "Gioia del Colle IGP", "year": "2024", "price": "€ 30,00", "grapes": "Primitivo", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "leone-de-castris": {
                "name": "Leone de Castris",
                "wines": [
                    {"name": "Five Roses 2025", "appellation": "Salento IGT", "year": "2025", "price": "€ 25,00", "grapes": "Malvasia Nera, Negroamaro", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "morasinsi-rosato": {
                "name": "Morasinsi",
                "wines": [
                    {"name": "Piana dei Sassi 2023", "appellation": "Puglia IGP", "year": "2023", "price": "€ 40,00", "grapes": "Aglianico", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "pierfabio-mastronardi-rosato": {
                "name": "Pierfabio Mastronardi Vignaiolo",
                "wines": [
                    {"name": "Mammamè Rosato 2023", "appellation": "Puglia IGP", "year": "2023", "price": "€ 35,00", "grapes": "Primitivo", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "simone-santoro-rosato": {
                "name": "Simone Santoro",
                "wines": [
                    {"name": "Truddu", "appellation": "Valle d'Itria", "year": "S.A.", "price": "€ 30,00", "grapes": "Susumaniello", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
        },
    },

    "orange": {
        "label": "Orange Wine",
        "icon": "🍊",
        "producers": {
            "ca-rugate": {
                "name": "Cà Rugate",
                "wines": [
                    {"name": "Bucciato – Soave Superiore Classico 2022", "appellation": "Soave DOC Classico", "year": "2022", "price": "€ 60,00", "grapes": "Garganega", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "microbio-orange": {
                "name": "Microbio",
                "wines": [
                    {"name": "Brutal!!! 2022", "appellation": "Castilla y León", "year": "2022", "price": "€ 50,00", "grapes": "Verdejo", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "pierfabio-mastronardi-orange": {
                "name": "Pierfabio Mastronardi Vignaiolo",
                "wines": [
                    {"name": "Sullerocce 2021", "appellation": "Valle d'Itria", "year": "2021", "price": "€ 55,00", "grapes": "Verdeca", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "simone-santoro-orange": {
                "name": "Simone Santoro",
                "wines": [
                    {"name": "Noscia Orange 2024", "appellation": "Puglia", "year": "2024", "price": "€ 60,00", "grapes": "Francavilla", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
        },
    },

    "rossi": {
        "label": "Vini Rossi / Red Wine",
        "icon": "🍷",
        "producers": {
            "agricola-querciabella": {
                "name": "Agricola Querciabella",
                "wines": [
                    {"name": "Querciabella Riserva 2020", "appellation": "Chianti Classico DOCG", "year": "2020", "price": "€ 80,00", "grapes": "Sangiovese", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "agricole-vallone": {
                "name": "Agricole Vallone",
                "wines": [
                    {"name": "Graticciaia 2001", "appellation": "Salento Rosso IGT", "year": "2001", "price": "€ 250,00", "grapes": "Negroamaro", "volume": "750 ml", "abv": "14% vol."},
                    {"name": "Graticciaia 2013", "appellation": "Salento Rosso IGT", "year": "2013", "price": "€ 135,00", "grapes": "Negroamaro", "volume": "750 ml", "abv": "14.5% vol."},
                ],
            },
            "antinori-rosso": {
                "name": "Antinori",
                "wines": [
                    {"name": "Guado al Tasso 2005", "appellation": "Bolgheri DOC", "year": "2005", "price": "€ 300,00", "grapes": "Cabernet Sauvignon, Merlot, Cabernet Franc, Petit Verdot", "volume": "750 ml", "abv": "14.5% vol."},
                ],
            },
            "brigaldara": {
                "name": "Brigaldara",
                "wines": [
                    {"name": "Case Vecie 2018", "appellation": "Amarone della Valpolicella DOCG", "year": "2018", "price": "€ 85,00", "grapes": "Corvinone, Corvina, Rondinella", "volume": "750 ml", "abv": "16% vol."},
                ],
            },
            "casanova-di-neri": {
                "name": "Casanova di Neri",
                "wines": [
                    {"name": "Brunello di Montalcino 2020", "appellation": "Brunello di Montalcino DOCG", "year": "2020", "price": "€ 100,00", "grapes": "Sangiovese Grosso", "volume": "750 ml", "abv": "15% vol."},
                ],
            },
            "ceretto": {
                "name": "Ceretto",
                "wines": [
                    {"name": "Barbaresco 2020", "appellation": "Barbaresco DOCG", "year": "2020", "price": "€ 100,00", "grapes": "Nebbiolo", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "chateau-la-mission": {
                "name": "Château La Mission",
                "wines": [
                    {"name": "Lalande-de-Pomerol 2004", "appellation": "Appellation Lalande de Pomerol Contrôlée", "year": "2004", "price": "€ 100,00", "grapes": "Cabernet Sauvignon, Merlot", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "chateau-malescot": {
                "name": "Château Malescot Saint-Exupéry",
                "wines": [
                    {"name": "3ème Grand Cru Classé 1999", "appellation": "3ème Grand Cru Classé", "year": "1999", "price": "€ 150,00", "grapes": "Cabernet Franc, Cabernet Sauvignon, Petit Verdot", "volume": "750 ml", "abv": "14.5% vol."},
                ],
            },
            "chateau-duhart-milon": {
                "name": "Château Duhart-Milon",
                "wines": [
                    {"name": "Moulin de Duhart 2020", "appellation": "Pauillac AOC", "year": "2020", "price": "€ 90,00", "grapes": "Cabernet Sauvignon, Merlot", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "gianfranco-fino": {
                "name": "Gianfranco Fino",
                "wines": [
                    {"name": "Jo 2023", "appellation": "Salento IGT", "year": "2023", "price": "€ 85,00", "grapes": "Negroamaro", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "grattammacco": {
                "name": "Grattammacco",
                "wines": [
                    {"name": "Bolgheri Rosso 2024", "appellation": "Bolgheri DOC", "year": "2024", "price": "€ 50,00", "grapes": "Cabernet Sauvignon, Merlot, Cabernet Franc, Sangiovese, Petit Verdot", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "la-stoppa": {
                "name": "La Stoppa",
                "wines": [
                    {"name": "Macchiona 2016", "appellation": "Emilia IGT", "year": "2016", "price": "€ 70,00", "grapes": "Barbera, Bonarda", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "lino-maga": {
                "name": "Lino Maga",
                "wines": [
                    {"name": "Barbacarlo 2022", "appellation": "Broni Oltrepò Pavese", "year": "2022", "price": "€ 150,00", "grapes": "Croatina, Uva Rara, Vespolina", "volume": "750 ml", "abv": "16.5% vol."},
                ],
            },
            "luigi-tecce": {
                "name": "Luigi Tecce",
                "wines": [
                    {"name": "Poliphemo Taurasi 2011", "appellation": "Taurasi DOCG", "year": "2011", "price": "€ 150,00", "grapes": "Aglianico", "volume": "750 ml", "abv": "15% vol."},
                ],
            },
            "masso-antico": {
                "name": "Masso Antico",
                "wines": [
                    {"name": "Primitivo Ice", "appellation": "Gioia del Colle DOC", "year": "S.A.", "price": "€ 40,00", "grapes": "Primitivo", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "morasinsi-rosso": {
                "name": "Morasinsi",
                "wines": [
                    {"name": "Il Franco, Il Fine, Il Selvaggio 2019", "appellation": "Puglia IGP", "year": "2019", "price": "€ 45,00", "grapes": "Nero di Troia", "volume": "750 ml", "abv": "12% vol."},
                ],
            },
            "morella": {
                "name": "Morella",
                "wines": [
                    {"name": "Old Vine 2014", "appellation": "Salento IGT", "year": "2014", "price": "€ 100,00", "grapes": "Primitivo", "volume": "750 ml", "abv": "15% vol."},
                ],
            },
            "occhipinti": {
                "name": "Occhipinti",
                "wines": [
                    {"name": "Il Frappato 2023", "appellation": "Vittoria", "year": "2023", "price": "€ 60,00", "grapes": "Frappato di Vittoria", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "oasi-degli-angeli": {
                "name": "Oasi degli Angeli",
                "wines": [
                    {"name": "Kurni 2019", "appellation": "Marche IGT", "year": "2019", "price": "€ 180,00", "grapes": "Montepulciano", "volume": "750 ml", "abv": "14.5% vol."},
                ],
            },
            "poderi-colla": {
                "name": "Poderi Colla",
                "wines": [
                    {"name": "Nebbiolo d'Alba Cascine Drago 2023", "appellation": "Nebbiolo d'Alba DOC", "year": "2023", "price": "€ 50,00",  "grapes": "Nebbiolo", "volume": "750 ml", "abv": "14% vol."},
                    {"name": "Barolo DOCG Bussia Dardi Le Rose 2020", "appellation": "Barolo DOCG",       "year": "2020", "price": "€ 85,00",  "grapes": "Nebbiolo", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "quintodecimo-rosso": {
                "name": "Quintodecimo",
                "wines": [
                    {"name": "Vigna Quintodecimo Riserva 2005", "appellation": "Taurasi DOCG", "year": "2005", "price": "€ 400,00", "grapes": "Aglianico", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "schola-sarmenti": {
                "name": "Schola Sarmenti",
                "wines": [
                    {"name": "Antieri 2024", "appellation": "Salento IGT", "year": "2024", "price": "€ 50,00", "grapes": "Susumaniello", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
            "travaglini": {
                "name": "Travaglini",
                "wines": [
                    {"name": "Tre Vigne 2017", "appellation": "Gattinara DOCG", "year": "2017", "price": "€ 90,00", "grapes": "Nebbiolo", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "villa-diamante": {
                "name": "Villa Diamante",
                "wines": [
                    {"name": "Taurasi Pater Nobilis Riserva", "appellation": "Taurasi DOCG", "year": "S.A.", "price": "€ 55,00", "grapes": "Aglianico", "volume": "750 ml", "abv": "14% vol."},
                ],
            },
        },
    },

    "dolci": {
        "label": "Vini Dolci / Sweet Wine",
        "icon": "🍯",
        "producers": {
            "agricola-polvanera": {
                "name": "Agricola Polvanera",
                "wines": [
                    {"name": "Aleatico Passito 2024", "appellation": "Valle d'Itria IGT", "year": "2024", "price": "€ 25,00", "grapes": "Aleatico", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "anselmi-dolce": {
                "name": "Anselmi",
                "wines": [
                    {"name": "I Capitelli 2023", "appellation": "Veneto IGT", "year": "2023", "price": "€ 65,00", "grapes": "Garganega", "volume": "750 ml", "abv": "12.5% vol."},
                ],
            },
            "chateau-climens": {
                "name": "Château Climens",
                "wines": [
                    {"name": "Cypres de Climens 2010", "appellation": "Barsac AOC", "year": "2010", "price": "€ 80,00", "grapes": "Semillon", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "chateau-d-yquem": {
                "name": "Château d'Yquem",
                "wines": [
                    {"name": "Château d'Yquem 2019", "appellation": "Sauternes AOC", "year": "2019", "price": "€ 300,00", "grapes": "Sauvignon Blanc, Semillon", "volume": "375 ml", "abv": "14.5% vol."},
                ],
            },
            "chateau-guiraud": {
                "name": "Château Guiraud",
                "wines": [
                    {"name": "Sauternes 1er Cru Classé 2019", "appellation": "Sauternes AOC", "year": "2019", "price": "€ 150,00", "grapes": "Sauvignon Blanc, Semillon", "volume": "750 ml", "abv": "13.5% vol."},
                ],
            },
            "fattoria-monticino-rosso": {
                "name": "Fattoria Monticino Rosso",
                "wines": [
                    {"name": "Albana di Romagna Passito 2021", "appellation": "Romagna Albana Passito", "year": "2021", "price": "€ 40,00", "grapes": "Albana", "volume": "750 ml", "abv": "13% vol."},
                ],
            },
            "gianni-doglia": {
                "name": "Gianni Doglia",
                "wines": [
                    {"name": "Moscato d'Asti 2025", "appellation": "Moscato d'Asti DOCG", "year": "2025", "price": "€ 30,00", "grapes": "Moscato Bianco", "volume": "750 ml", "abv": "5% vol."},
                ],
            },
            "giovanni-dri": {
                "name": "Giovanni Dri",
                "wines": [
                    {"name": "Il Roncat Uve Decembrine 2019", "appellation": "Ramandolo DOCG", "year": "2019", "price": "€ 60,00", "grapes": "Verduzzo", "volume": "375 ml", "abv": "12% vol."},
                ],
            },
            "moscato-di-trani-di-filippo": {
                "name": "Moscato di Trani di Franco di Filippo",
                "wines": [
                    {"name": "Estasi Passito Liberty 2018", "appellation": "Moscato di Trani DOC", "year": "2018", "price": "€ 50,00", "grapes": "Moscato", "volume": "500 ml", "abv": "13.5% vol."},
                ],
            },
            "muri-gries": {
                "name": "Muri-Gries",
                "wines": [
                    {"name": "Abtei Muri Vendemmia Tardiva 2023", "appellation": "Alto Adige DOC", "year": "2023", "price": "€ 60,00", "grapes": "Moscato Rosa", "volume": "375 ml", "abv": "13.5% vol."},
                ],
            },
            "nicosia": {
                "name": "Nicosia",
                "wines": [
                    {"name": "Zibibbo Liquoroso S.A.", "appellation": "Terre Siciliane IGT", "year": "S.A.", "price": "€ 30,00", "grapes": "Zibibbo", "volume": "500 ml", "abv": "16% vol."},
                ],
            },
            "villa-schinosa-dolce": {
                "name": "Villa Schinosa",
                "wines": [
                    {"name": "Moscato di Trani 2024", "appellation": "Moscato di Trani DOC", "year": "2024", "price": "€ 30,00", "grapes": "Moscato", "volume": "500 ml", "abv": "14.5% vol."},
                ],
            },
        },
    },
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/wines")
def wines():
    return render_template("wines.html", wines=WINES)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5050)),
        debug=True
    )
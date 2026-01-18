from multifaweb import app
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///multifaweb.db'
db = SQLAlchemy(app)


class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    image = db.Column(db.String(255), nullable=False)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(500), nullable=False)    


@app.route('/')
@app.route('/home')
def home_page():
    return render_template('home.html')

@app.route('/prodotti')
def prodotti_page():
    items = [
    {"_id": "1", "name": "Motosega", "image": "prodotto_1.png", "price": 128, "description": "Il Motosega elettrica Bosch 40 è progettato per tagli rapidi e senza sforzo"},
    {"_id": "2", "name": "Tagliasiepi", "image": "prodotto_2.png", "price": 260, "description": "Il tagliasiepi Makita DUH602Z è progettato per l'uso intensivo nella cura delle siepi"},
    {"_id": "3", "name": "Biotrituratore", "image": "prodotto_3.png", "price": 920, "description": "Il biotrituratore Hyundai è progettato per lo smaltimento dei residui di potatura"},
    {"_id": "4", "name": "Troncarami", "image": "prodotto_4.png", "price": 30, "description": "La forbice troncarami è progettata per il taglio di rami di legno duro e secchi"},
    {"_id": "5", "name": "Spaccalegna", "image": "prodotto_5.png", "price": 350, "description": "Lo spaccalegna Scheppach è progettato per spaccare legna con lunghezze fino a 52 cm"},
    {"_id": "6", "name": "Trapano", "image": "prodotto_6.png", "price": 160, "description": "Trapano a percussione progettato per forare e avvitare in modo affidabile ed efficiente"},
    {"_id": "7", "name": "Livella Laser", "image": "prodotto_7.png", "price": 60, "description": "La Livella Laser Stanley è ideale per lavori di posa, montaggio e allineamento"},
    {"_id": "8", "name": "Sega circolare", "image": "prodotto_8.png", "price": 230, "description": "La sega circolare Makita è progettata per tagli precisi su legno"},
    {"_id": "9", "name": "Kit utensili", "image": "prodotto_9.png", "price": 50, "description": "Kit cacciaviti e pinze, tutto comodamente riposto in una tasca con zip"},
    {"_id": "10", "name": "Saldatore", "image": "prodotto_10.png", "price": 110, "description": "La saldatrice inverter DC è progettata per fornire risultati di saldatura efficienti e pratici"},
    {"_id": "11", "name": "Condizionatore", "image": "prodotto_11.png", "price": 300, "description": "Il condizionatore è progettato per offrire un raffreddamento e riscaldamento efficienti"},
    {"_id": "12", "name": "Scaldacqua", "image": "prodotto_12.png", "price": 700, "description": "Lo scaldacqua ha una capacità di 100 litri e funziona ad aria ambiente"},
    {"_id": "13", "name": "Caldaia", "image": "prodotto_13.png", "price": 620, "description": "Caldaia a condensazione avanzata, ideale per installazioni interne ed esterne"},
    {"_id": "14", "name": "Disgorgante", "image": "prodotto_14.png", "price": 10, "description": "Progettato per rimuovere rapidamente ostruzioni e depositi nei tubi"},
    {"_id": "15", "name": "Sgombratutto", "image": "prodotto_15.png", "price": 16, "description": "Spirale sgombratutto a molla in acciaio completamente flessibile"},
    {"_id": "16", "name": "Videocitofono", "image": "prodotto_16.png", "price": 850, "description": "Videocitofono 1080P, touch screen da 7 pollici, sbloccabile, citofono bidirezionale"},
    {"_id": "17", "name": "Centralino", "image": "prodotto_17.png", "price": 70, "description": "Centralino da parete Bticino con portello trasparente"},
    {"_id": "18", "name": "Presa bipasso", "image": "prodotto_18.png", "price": 2, "description": "Presa bipasso bivalente 1 modulo ad innesto 16A 2P+E P17/11 tipo italiano"},
    {"_id": "19", "name": "Caricabatterie", "image": "prodotto_19.png", "price": 25, "description": "Caricabatterie universale progettato per batterie ricaricabili AA, AAA, C e D"},
    {"_id": "20", "name": "Pannello solare", "image": "prodotto_20.png", "price": 600, "description": "Pannello solare termico per acqua calda sanitaria in acciaio inox da 180 litri"},
    {"_id": "21", "name": "Sgabello", "image": "prodotto_21.png", "price": 50, "description": "Lo sgabello in alluminio è progettato per garantire stabilità e sicurezza durante l'uso"},
    {"_id": "22", "name": "Telo copritutto", "image": "prodotto_22.png", "price": 2, "description": "Ideale per proteggere superfici durante lavori di pittura e ristrutturazione"},
    {"_id": "23", "name": "Spatola", "image": "prodotto_23.png", "price": 13, "description": "Spatola idale per pittori e professionisti del settore. Lama in acciaio di alta qualità"},
    {"_id": "24", "name": "Rullo", "image": "prodotto_24.png", "price": 9, "description": "Rullo completo in microfibra, progettato per un'applicazione uniforme di idropitture"},
    {"_id": "25", "name": "Plafone", "image": "prodotto_25.png", "price": 2, "description": "Il plafone Maurer è un accessorio ideale per lavori di pittura e decorazione."},
    {"_id": "26", "name": "Pialla per gesso", "image": "prodotto_26.png", "price": 19, "description": "Pialla per Gesso 470x70 mm con manico in Legno di Faggio e lame in acciaio"},
    {"_id": "27", "name": "Lastra pvc", "image": "prodotto_27.png", "price": 56, "description": "Il suo design classico è particolarmente adatto alle costruzioni antiche"},
    {"_id": "28", "name": "Curva tecnica", "image": "prodotto_28.png", "price": 45, "description": "La Curva Tecnica Regolabile è progettata per scarichi WC a pavimento"},
    {"_id": "29", "name": "Impermeabile", "image": "prodotto_29.png", "price": 30, "description": "Progettato per offrire una protezione completa dagli agenti atmosferici"},
    {"_id": "30", "name": "Sollevatore", "image": "prodotto_30.png", "price": 220, "description": "Questo argano consente di sollevare comodamente e carichi pesanti"},
    {"_id": "31", "name": "Finestra", "image": "prodotto_31.png", "price": 150, "description": "Finestra in pvc bianco 40x100 con apertura a destra e funzione girevole"},
    {"_id": "32", "name": "Portone blindato", "image": "prodotto_32.png", "price": 1200, "description": "Portone per interno con cilindro europeo a due ante, con pannelli in colore noce"},
    {"_id": "33", "name": "Scala a chiocciola", "image": "prodotto_33.png", "price": 900, "description": "Gradini in legno di faggio e una struttura in metallo verniciato di colore nero"},
    {"_id": "34", "name": "Morale", "image": "prodotto_34.png", "price": 10, "description": "Realizzato in abete massello, essiccato e non trattato"},
    {"_id": "35", "name": "Finestra da tetto", "image": "prodotto_35.png", "price": 15, "description": "Dotata di raccordo e grembiule per un'installazione semplice e veloce"},
    {"_id": "36", "name": "Piedino regolabile", "image": "prodotto_36.png", "price": 1, "description": "Il piedino regolabile in acciaio cromato è un accessorio ideale per mobili"},
    {"_id": "37", "name": "Maniglia antica", "image": "prodotto_37.png", "price": 11, "description": "Finitura in stile antico. Aggiunge un tocco di eleganza a qualsiasi ambiente"},
    {"_id": "38", "name": "Cerniera", "image": "prodotto_38.png", "price": 1, "description": "E' completa di basetta e si monta facilmente sull'anta utilizzando 2 viti"},
    {"_id": "39", "name": "Staffa tv", "image": "prodotto_39.png", "price": 7, "description": "Supporto a muro universale per televisori e monitor LCD, realizzato in acciaio"},
    {"_id": "40", "name": "Chiusura", "image": "prodotto_40.png", "price": 5, "description": "Gancio a leva progettato per ante di armadi e guardaroba"}
]

    return render_template('prodotti.html', items=items)


@app.route('/contatti')
def contatti_page():
    return render_template('contatti.html')

@app.route('/chisiamo')
def chisiamo_page():
    return render_template('chisiamo.html')
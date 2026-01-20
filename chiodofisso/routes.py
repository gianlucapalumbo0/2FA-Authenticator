from chiodofisso import app
from flask import render_template
from chiodofisso.models import Product

@app.route('/')
@app.route('/home')
def home_page():
    return render_template('home.html')

@app.route('/prodotti')
def prodotti_page():
    products =  Product.query.all()
    return render_template('prodotti.html', products=products)


@app.route('/contatti')
def contatti_page():
    return render_template('contatti.html')

@app.route('/chisiamo')
def chisiamo_page():
    return render_template('chisiamo.html')
from chiodofisso import app
from flask import render_template, redirect, url_for, flash
from chiodofisso.models import Product, User
from chiodofisso.forms import RegisterForm
from chiodofisso import db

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


@app.route('/register', methods = ['GET', 'POST'])
def register_page():
    form = RegisterForm()

    if form.validate_on_submit():
        user_to_create = User(username = form.username.data,
                              email_address = form.email_address.data,
                              password_hash = form.password1.data)
        
        db.session.add(user_to_create)
        db.session.commit()
        return redirect(url_for('home_page'))
    
    # Controlla se ci sono errori nel form
    if form.errors != {}:  # se il dizionario degli errori NON è vuoto, significa che ci sono errori
        for err_msg in form.errors.values():  # ciclo su ogni lista di messaggi di errore
            flash(f"C'è stato un errore durante la creazione dell'utente: {err_msg}", category="danger")  # stampa l'errore in console



    return render_template('register.html', form=form)
from chiodofisso import app
from flask import render_template, redirect, url_for, flash, request
from chiodofisso.models import Product, User
from chiodofisso.forms import RegisterForm, LoginForm, PurchaseProductForm
from chiodofisso import db
from flask_login import login_user, logout_user, login_required, current_user

@app.route('/')
@app.route('/home')
def home_page():
    return render_template('home.html')

@app.route('/prodotti',  methods = ['GET', 'POST'])
def prodotti_page():
    purchase_form = PurchaseProductForm()
    if request.method == 'POST':
        purchase_product = request.form.get('purchase_product')
        p_product_object = Product.query.filter_by(name=purchase_product).first()

        if p_product_object:
            if current_user.can_purchase(p_product_object):
                p_product_object.owner = current_user.id
                current_user.budget -= p_product_object.price
                db.session.commit()
                flash(f'Hai acquistato il prodotto: {p_product_object.name} al prezzo di {p_product_object.price}€', category='success')
            else:
                flash('Saldo insufficiente per completare l\'acquisto!', category='danger')
        else:
            flash('Errore, riprova più tardi!', category='danger')
        
        return redirect(url_for('prodotti_page'))

    products =  Product.query.all()

    return render_template('prodotti.html', products=products, purchase_form=purchase_form)


@app.route('/register', methods = ['GET', 'POST'])
def register_page():
    form = RegisterForm()

    if form.validate_on_submit():
        user_to_create = User(username = form.username.data,
                              email_address = form.email_address.data,
                              password = form.password1.data)
        
        db.session.add(user_to_create)
        db.session.commit()
        flash(f'Registrazione avvenuta con successo! Provedi al login', category='success')
        return redirect(url_for('home_page'))
    
    # Controlla se ci sono errori nel form
    if form.errors != {}:  # se il dizionario degli errori NON è vuoto, significa che ci sono errori
        for err_msg in form.errors.values():  # ciclo su ogni lista di messaggi di errore
            flash(f"C'è stato un errore durante la creazione dell'utente: {err_msg}", category="danger")  # stampa l'errore in console

    return render_template('register.html', form=form)



@app.route('/login', methods = ['GET', 'POST'])
def login_page():
    form = LoginForm()

    if form.validate_on_submit():
        attempted_user = User.query.filter_by(username=form.username.data).first()
        if attempted_user and attempted_user.check_password_correction(form.password.data):
            login_user(attempted_user)
            flash(f'Successo! Hai effettuato il login come: {attempted_user.username}', category='success')
            return redirect(url_for('home_page'))
        else:
            flash('Username e password non corrispondono! Riprova.', category='danger')

    return render_template('login.html', form=form)


@app.route('/profile')
def profile_page():
    return render_template('profile.html')


@app.route('/logout')
def logout_page():
    logout_user()
    flash('Hai effettuato il logout!', category='info')
    return redirect(url_for('home_page'))



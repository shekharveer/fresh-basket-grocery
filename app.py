from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Secret key for login session
app.secret_key = 'freshbasket-secret-key'

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# -------------------- MODELS --------------------

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=True)
    address = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(15), nullable=False)
    password = db.Column(db.String(100), nullable=False)


class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    message = db.Column(db.Text, nullable=False)


# -------------------- ROUTES --------------------

@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/products')
def products():
    return render_template('products.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


# -------------------- LOGIN --------------------

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        # Find customer by email
        customer = Customer.query.filter_by(email=email).first()

        # Check login details
        if customer and customer.password == password:

            # Store customer information in session
            session['customer_id'] = customer.id
            session['customer_name'] = customer.name
            session['customer_email'] = customer.email

            return redirect(url_for('home'))

        else:
            return render_template(
                'login.html',
                error='Invalid email or password'
            )

    return render_template('login.html')


# -------------------- HOME --------------------

@app.route('/')
def home():
    return render_template('home.html')


# -------------------- SIGNUP --------------------

@app.route('/signup', methods=['GET', 'POST'])
def signup():

    print("ROUTE HIT:", request.method)

    if request.method == 'POST':

        print("FORM DATA:", request.form)

        customer = Customer(
            name=request.form['name'],
            email=request.form['email'],
            address=request.form['address'],
            phone=request.form['phone'],
            password=request.form['password']
        )

        db.session.add(customer)
        db.session.commit()

        return redirect(url_for('login'))

    return render_template('signup.html')


# -------------------- LOGOUT --------------------

@app.route('/logout')
def logout():

    session.clear()

    return redirect(url_for('home'))


# -------------------- FEEDBACK --------------------

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():

    if request.method == 'POST':

        fb = Feedback(
            name=request.form['name'],
            email=request.form['email'],
            message=request.form['message']
        )

        db.session.add(fb)
        db.session.commit()

    return render_template('feedback.html')


# -------------------- RUN --------------------

if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(port=5197, debug=True)
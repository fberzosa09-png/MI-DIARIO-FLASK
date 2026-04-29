from flask import Flask, render_template, request, redirect, session, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# 1. Configuración de la Base de Datos
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 2. Llave secreta (Indispensable para que funcione 'session')
app.secret_key = 'my_top_secret_123'

# 3. Modelos de la Base de Datos (Tablas)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

class Card(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    subtitle = db.Column(db.String(100), nullable=False)
    text = db.Column(db.Text, nullable=False)
    user_email = db.Column(db.String(100), nullable=False)

# --- RUTAS DE LA APLICACIÓN ---

# Página de Inicio (Muestra las notas del usuario logueado)
@app.route('/index')
def index():
    email = session.get('user_email')
    if not email:
        return redirect(url_for('login'))
    
    # Tarea #4: Filtrar tarjetas por el email del usuario en sesión
    cards = Card.query.filter_by(user_email=email).all()
    return render_template('index.html', cards=cards)

# Ruta de Registro
@app.route('/registration', methods=['GET', 'POST'])
def registration():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        new_user = User(email=email, password=password)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('registration.html')

# Ruta de
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portafolio.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Mensaje(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    correo = db.Column(db.String(100), nullable=False)
    asunto = db.Column(db.String(100), nullable=True)
    contenido = db.Column(db.Text, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/enviar-formulario', methods=['POST'])
def enviar_formulario():
    nombre = request.form.get('name')
    correo = request.form.get('email')
    asunto = request.form.get('subject')
    contenido = request.form.get('message')
    
    if nombre and correo and contenido:
        nuevo_mensaje = Mensaje(nombre=nombre, correo=correo, asunto=asunto, contenido=contenido)
        db.session.add(nuevo_mensaje)
        db.session.commit()
        
    return redirect(url_for('index'))

@app.route('/ver-mensajes')
def ver_mensajes():
    todos_los_mensajes = Mensaje.query.all()
    
    html = "<h1>Mensajes Recibidos</h1><ul>"
    for m in todos_los_mensajes:
        html += f"<li><b>{m.nombre}</b> ({m.correo}) - Asunto: {m.asunto if m.asunto else 'Sin asunto'}<br>Mensaje: {m.contenido}</li><hr>"
    html += "</ul><a href='/'>Volver al inicio</a>"
    
    return html

if __name__ == "__main__":
    app.run(debug=True)
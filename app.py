from flask import Flask, redirect, render_template, request, url_for, session

app = Flask(__name__)
app.secret_key = "llaveSecretaOmg"

@app.route('/')
def index():
    # Solo permite el acceso si hay sesión activa
    if 'email' in session:
        return render_template('index.html', email=session['email'])
    return redirect(url_for('login'))

@app.route('/novedades')
def novedades():
    return render_template('novedades.html')

@app.route('/productos')
def productos():
    return render_template('productos.html')

@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        correo = request.form['email']
        password = request.form['password']
        session['email'] = correo  # Guarda la sesión
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('email', None)  # Elimina la sesión
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)

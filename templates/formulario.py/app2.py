from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html', titulo="Inicio")

@app.route('/contacto', methods=['GET', 'POST'])
def contacto():
    if request.method == 'POST':
        # Obtener los datos del formulario
        nombre = request.form['nombre']
        email = request.form['email']
        mensaje = request.form['mensaje']
        
        # Redirigir a la página de confirmación con los datos
        return redirect(url_for('confirmacion', 
                              nombre=nombre, 
                              email=email, 
                              mensaje=mensaje))
    
    return render_template('contacto.html', titulo="Contacto")

@app.route('/confirmacion')
def confirmacion():
    # Obtener los datos de la URL
    nombre = request.args.get('nombre', '')
    email = request.args.get('email', '')
    mensaje = request.args.get('mensaje', '')
    
    return render_template('confirmacion.html', 
                         titulo="Confirmación",
                         nombre=nombre,
                         email=email,
                         mensaje=mensaje)

@app.route('/acerca')
def acerca():
    return render_template('acerca.html', titulo="Acerca de")

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template

# Crear una instancia de la aplicación Flask
app = Flask(__name__)

# Definir la ruta para la página de inicio
@app.route('/')
def inicio():
    # Renderizar la plantilla index.html y pasarle el título
    return render_template('index.html', titulo="Inicio")

# Ruta para la página de contacto
@app.route('/contacto')
def contacto():
    return render_template('contacto.html', titulo="Contacto")

# Ruta para la página acerca de
@app.route('/acerca')
def acerca():
    return render_template('acerca.html', titulo="Acerca de")

# Ejecutar la aplicación si este archivo es el principal
if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Usuarios registrados previamente según instrucciones
USUARIOS = {
    "juan": {"password": "admin", "mensaje": "Bienvenido Administrador juan"},
    "pepe": {"password": "user", "mensaje": "Bienvenido Usuario pepe"}
}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/inicio')
def volver_inicio():
    return redirect(url_for('index'))


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = ""
    edad = None
    cantidad = None
    total_sin_descuento = None
    descuento = None
    total_pagar = None
    error = None

    if request.method == 'POST':
        try:
            nombre = request.form.get('nombre', '').strip()
            edad = int(request.form.get('edad', 0))
            cantidad = int(request.form.get('cantidad', 0))

            if not nombre or edad < 0 or cantidad <= 0:
                error = "Por favor, ingresa datos válidos en todos los campos."
            else:
                valor_tarro = 9000
                total_sin_descuento = cantidad * valor_tarro

                # Cálculo de porcentaje de descuento según rango de edad
                if 18 <= edad <= 30:
                    porcentaje_desc = 0.15
                elif edad > 30:
                    porcentaje_desc = 0.25
                else:
                    porcentaje_desc = 0.0

                descuento = round(total_sin_descuento * porcentaje_desc, 1)
                total_pagar = round(total_sin_descuento - descuento, 1)

        except ValueError:
            error = "Error: La edad y la cantidad deben ser números enteros."

    return render_template(
        'ejercicio1.html',
        nombre=nombre,
        edad=edad,
        cantidad=cantidad,
        total_sin_descuento=total_sin_descuento,
        descuento=descuento,
        total_pagar=total_pagar,
        error=error
    )


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    usuario = ""
    mensaje = None
    es_error = False

    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip()
        contrasena = request.form.get('contrasena', '').strip()

        if usuario in USUARIOS and USUARIOS[usuario]["password"] == contrasena:
            mensaje = USUARIOS[usuario]["mensaje"]
            es_error = False
        else:
            mensaje = "Usuario o contraseña incorrectos"
            es_error = True

    return render_template(
        'ejercicio2.html',
        usuario=usuario,
        mensaje=mensaje,
        es_error=es_error
    )


if __name__ == '__main__':
    app.run(debug=True)
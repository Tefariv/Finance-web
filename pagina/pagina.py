from flask import Flask, render_template, request
import os

# Verificar que estamos en el directorio correcto
current_dir = os.path.dirname(os.path.abspath(__file__))
templates_dir = os.path.join(current_dir, "templates")
static_dir = os.path.join(current_dir, "static")

print(f"Directorio actual: {current_dir}")
print(f"Directorio de templates: {templates_dir}")
print(f"Directorio de static: {static_dir}")
print(f"Templates existe: {os.path.exists(templates_dir)}")
print(f"Static existe: {os.path.exists(static_dir)}")

app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route("/")
def inicio():
    return render_template("inicio.html")

@app.route("/aprender")
def aprender():
    return render_template("aprender.html")

@app.route("/crear", methods=["GET", "POST"])
def crear():
    tasa = None
    tipo = None
    if request.method == "POST":
        inicial = float(request.form["inicial"])
        final = float(request.form["final"])
        # si no pides n, dejamos n=1
        n = 1  

        # Verificamos qué formulario envió
        if "simple" in request.form:  # botón del interés simple
            tasa = ((final - inicial) / (inicial * n)) * 100
            tipo = "simple"
        elif "compuesto" in request.form:  # botón del interés compuesto
            tasa = (((final / inicial) ** (1/n)) - 1) * 100
            tipo = "compuesto"

    return render_template("crear.html", tasa=tasa, tipo=tipo)

@app.route("/mover", methods=["GET", "POST"])
def mover():
    costo = None
    if request.method == "POST":
        monto = float(request.form["monto"])
        costo = monto * 0.004  # 4x1000
    return render_template("mover.html", costo=costo)

@app.route("/EA", methods=["GET", "POST"])
def EA():
    resultado = None
    error = None
    interes_ganado = None

    if request.method == "POST":
        try:
            # Validar y obtener el monto inicial
            inicial_str = request.form.get("inicial", "").strip()
            if not inicial_str:
                raise ValueError("El monto inicial es requerido")
            inicial = float(inicial_str)
            if inicial <= 0:
                raise ValueError("El monto inicial debe ser mayor a 0")

            # Validar y obtener los meses
            meses_str = request.form.get("meses", "").strip()
            if not meses_str:
                raise ValueError("El número de meses es requerido")
            meses = int(meses_str)
            if meses <= 0:
                raise ValueError("El número de meses debe ser mayor a 0")

            # Validar y obtener la tasa
            tasa_str = request.form.get("tasa", "").strip()
            if not tasa_str:
                raise ValueError("La tasa de interés es requerida")
            tasa = float(tasa_str)
            if tasa < 0:
                raise ValueError("La tasa de interés no puede ser negativa")

            # Convertir tasa de porcentaje a decimal
            tasa_decimal = tasa / 100

            # Calcular el valor final con interés compuesto
            resultado = inicial * ((1 + tasa_decimal) ** (meses / 12))
            interes_ganado = resultado - inicial

        except ValueError as e:
            error = str(e)
        except Exception:
            error = "Error inesperado. Por favor, verifica los datos ingresados."

    return render_template("EA.html", resultado=resultado, error=error, interes_ganado=interes_ganado)

if __name__ == "__main__":
    try:
        app.run(debug=True, port=5001, host='127.0.0.1')
    except Exception as e:
        print(f"Error al iniciar la aplicación: {e}")
        print("Intentando con puerto alternativo...")
        try:
            app.run(debug=True, port=5002, host='127.0.0.1')
        except Exception as e2:
            print(f"Error con puerto alternativo: {e2}")
            print("Por favor, verifica que no haya otros procesos usando los puertos 5001 o 5002")
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    # Centralizamos la información de la empresa para que sea dinámica
    datos_empresa = {
        "mision": "Proveer teclados de la más alta calidad que potencien la productividad y la experiencia de juego.",
        "vision": "Ser la marca líder en periféricos de alto rendimiento, fusionando diseño y tecnología.",
        "fundador": "Ing. Omar Ramírez Romero",
        "email": "or1438163@gmail.com"
    }
    return render_template("index.html", info=datos_empresa)

if __name__ == "__main__":
    # debug=True permite que el servidor se reinicie solo al detectar cambios
    app.run(debug=True)
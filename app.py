from flask import Flask, render_template, request, redirect, url_for, flash
from config import DevelopmentConfig
from models import db, Clientes, Pedidos, Pizzas, DetallePedido
from forms import PizzaForm
from datetime import datetime

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

db.init_app(app)

lista_pedidos = []


# -----------------------------
# PANTALLA PRINCIPAL
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def index():

    form = PizzaForm()

    if form.validate_on_submit():

        # Precio base según tamaño
        precio_base = 0

        if form.tamano.data == "chica":
            precio_base = 40
        elif form.tamano.data == "mediana":
            precio_base = 80
        elif form.tamano.data == "grande":
            precio_base = 120

        ingredientes_lista = form.ingredientes.data
        ingredientes = ",".join(ingredientes_lista)

        # Cada ingrediente cuesta $10
        extra_ingredientes = len(ingredientes_lista) * 10

        precio_total_pizza = precio_base + extra_ingredientes

        subtotal = precio_total_pizza * form.cantidad.data

        pedido = {
            "tamano": form.tamano.data,
            "ingredientes": ingredientes,
            "cantidad": form.cantidad.data,
            "precio": precio_total_pizza,
            "subtotal": subtotal
        }

        lista_pedidos.append(pedido)

        flash("Pizza agregada correctamente")

    return render_template("index.html", form=form, pedidos=lista_pedidos)


# -----------------------------
# QUITAR PIZZA DEL DETALLE
# -----------------------------
@app.route("/quitar/<int:index>")
def quitar(index):

    if index < len(lista_pedidos):
        lista_pedidos.pop(index)

    return redirect(url_for("index"))


# -----------------------------
# TERMINAR PEDIDO
# -----------------------------
@app.route("/terminar", methods=["POST"])
def terminar():

    # No permitir terminar si no hay pizzas
    if len(lista_pedidos) == 0:
        flash("Debes agregar al menos una pizza antes de terminar el pedido")
        return redirect(url_for("index"))

    nombre = request.form.get("nombre")
    direccion = request.form.get("direccion")
    telefono = request.form.get("telefono")

    # Guardar cliente
    cliente = Clientes(
        nombre=nombre,
        direccion=direccion,
        telefono=telefono
    )

    db.session.add(cliente)
    db.session.commit()

    # Calcular total del pedido
    total = sum(p["subtotal"] for p in lista_pedidos)

    # Guardar pedido
    pedido = Pedidos(
        id_cliente=cliente.id_cliente,
        fecha=datetime.now(),
        total=total
    )

    db.session.add(pedido)
    db.session.commit()

    # Guardar pizzas y detalle
    for p in lista_pedidos:

        pizza = Pizzas(
            tamano=p["tamano"],
            ingredientes=p["ingredientes"],
            precio=p["precio"]
        )

        db.session.add(pizza)
        db.session.commit()

        detalle = DetallePedido(
            id_pedido=pedido.id_pedido,
            id_pizza=pizza.id_pizza,
            cantidad=p["cantidad"],
            subtotal=p["subtotal"]
        )

        db.session.add(detalle)

    db.session.commit()

    flash(f"Pedido registrado correctamente. Total a pagar: ${total}")

    lista_pedidos.clear()

    return redirect(url_for("index"))


# -----------------------------
# VENTAS POR DIA
# -----------------------------
@app.route("/ventas_dia", methods=["GET", "POST"])
def ventas_dia():

    ventas = []

    if request.method == "POST":

        dia = request.form.get("dia")

        ventas = db.session.query(Pedidos, Clientes).join(Clientes).filter(
            db.func.dayname(Pedidos.fecha) == dia
        ).all()

    return render_template("ventas_dia.html", ventas=ventas)


# -----------------------------
# VENTAS POR MES
# -----------------------------
@app.route("/ventas_mes", methods=["GET", "POST"])
def ventas_mes():

    ventas = []
    total = 0

    if request.method == "POST":

        mes = request.form.get("mes")

        ventas = db.session.query(Pedidos, Clientes).join(Clientes).filter(
            db.func.monthname(Pedidos.fecha) == mes
        ).all()

        total = sum(v.Pedidos.total for v in ventas)

    return render_template("ventas_mes.html", ventas=ventas, total=total)


# -----------------------------
# INICIAR APP
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
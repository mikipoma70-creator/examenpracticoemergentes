from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Pedido, Producto, Cliente

bp_pedidos = Blueprint('pedidos', __name__)

@bp_pedidos.route('/')
def index():
    pedidos = Pedido.query.all()
    return render_template('pedidos/index.html', pedidos=pedidos)

@bp_pedidos.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    productos = Producto.query.all()
    clientes = Cliente.query.all()

    if request.method == 'POST':
        pedido = Pedido(
            monto=float(request.form['monto']),
            producto_id=int(request.form['producto_id']),
            cliente_id=int(request.form['cliente_id'])
        )
        db.session.add(pedido)
        db.session.commit()
        return redirect(url_for('pedidos.index'))

    return render_template('pedidos/form.html', productos=productos, clientes=clientes)

@bp_pedidos.route('/eliminar/<int:id>')
def eliminar(id):
    pedido = Pedido.query.get_or_404(id)
    db.session.delete(pedido)
    db.session.commit()
    return redirect(url_for('pedidos.index'))
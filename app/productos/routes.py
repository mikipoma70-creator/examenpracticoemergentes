from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Producto

bp_productos = Blueprint('productos', __name__)

@bp_productos.route('/')
def index():
    productos = Producto.query.all()
    return render_template('productos/index.html', productos=productos)

@bp_productos.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        producto = Producto(
            nombre=request.form['nombre'],
            precio=float(request.form['precio']),
            stock=int(request.form['stock'])
        )
        db.session.add(producto)
        db.session.commit()
        return redirect(url_for('productos.index'))
    return render_template('productos/form.html')

@bp_productos.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    producto = Producto.query.get_or_404(id)
    if request.method == 'POST':
        producto.nombre = request.form['nombre']
        producto.precio = float(request.form['precio'])
        producto.stock = int(request.form['stock'])
        db.session.commit()
        return redirect(url_for('productos.index'))
    return render_template('productos/form.html', producto=producto)

@bp_productos.route('/eliminar/<int:id>')
def eliminar(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return redirect(url_for('productos.index'))
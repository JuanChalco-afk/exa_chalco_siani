from flask import Flask, jsonify, request

app = Flask(__name__)

#ejer 1
@app.route("/")
def index():
    return "<h1>Bienvenidos al sistema productos </h1>"

@app.route("/acerca")
def acerca():
    return jsonify({
        "aplicacion": "Gestion de productos",
        "version": 1.0,
        "autor": "Chalco Siani Juan Omar"
    })

#ejer 2
productos=[
    {'id': 1, 'nombre': 'Laptop', 'precio': 5500},
    {'id': 2, 'nombre': 'Mouse', 'precio': 150},
    {'id': 3, 'nombre': 'Teclado', 'preci': 250},
]

@app.route("/productos",methods=['GET'])
def listar_productos():
    return jsonify(productos)

#2.1
@app.route("/productos/<int:id>",methods=['GET'])
def obtener_productos(id):
    producto = None
    for t in productos:
        if t['id'] == id:
            producto = t
            break
    if producto:
        return jsonify(producto)
    return jsonify({'error':'tarea no encontrada'}),404

#2.2
@app.route("/productos/", methods=['POST'])
def crear_producto():
    nuevo_producto = {
        'id':len(productos)+1,
        'nombre':request.json.get('nombre',''),
        'precio':request.json.get('precio', '')
    }
    productos.append(nuevo_producto)
    return jsonify(nuevo_producto,{'mensaje':'producto agregado correctamente'}),201
#para crear
#{"nombre": "monitor", "precio": 165}
#{"nombre": "parlantes", "precio": 125}

#2.3
@app.route("/productos/<int:id>", methods=['DELETE'])
def eliminar_producto(id):
    global productos
    productos = [ t for t in productos if t['id']!= id]
    return jsonify({'mensaje':'producto eliminado'}), 200


if __name__ == "__main__":
    app.run(debug=True)
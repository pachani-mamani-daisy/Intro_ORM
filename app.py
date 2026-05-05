from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///almacen.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- MODELO PRODUCTO ---
class Product(db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"Product({self.id}, '{self.name}', {self.price}, {self.stock})"

# --- OPERACIONES CRUD ---
def run_crud():
    with app.app_context():
        # 1. Crear tablas
        db.create_all()
        print("Base de datos creada.")

        # 2. CREATE (Insertar)
        p1 = Product(name="Teclado", price=150.0, stock=5)
        p2 = Product(name="Mouse", price=45.0, stock=10)
        db.session.add_all([p1, p2])
        db.session.commit()
        print("Productos insertados.")

        # 3. READ (Consultar)
        productos = Product.query.all()
        print(f"Lista de productos: {productos}")

        # 4. UPDATE (Actualizar)
        prod = Product.query.filter_by(name="Teclado").first()
        if prod:
            prod.price = 145.0
            db.session.commit()
            print("Producto actualizado.")

        # 5. DELETE (Eliminar)
        prod_del = Product.query.filter_by(name="Mouse").first()
        if prod_del:
            db.session.delete(prod_del)
            db.session.commit()
            print("Producto eliminado.")

if __name__ == "__main__":
    run_crud()
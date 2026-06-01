import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from faker import Faker
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base
from models import User, Producto

fake = Faker("es_ES")
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

CATEGORIAS = ["Electrónica", "Ropa", "Hogar", "Deportes", "Libros", "Alimentación"]

def crear_tablas():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    print("Tablas creadas")

def crear_admin(db: Session) -> User:
    admin = User(
        nombre="Admin Principal",
        email="admin@lab.com",
        password_hash=pwd_context.hash("admin123"),
        rol="admin",
        activo=True,
    )
    db.add(admin)
    db.flush()
    print(f"  Admin creado  → email: admin@lab.com | pass: admin123")
    return admin

def crear_usuarios(db: Session, n: int = 8):
    usuarios = []
    for i in range(n):
        password = f"pass{i+1}234"
        u = User(
            nombre=fake.name(),
            email=fake.unique.email(),
            password_hash=pwd_context.hash(password),
            rol="usuario",
            activo=True,
        )
        db.add(u)
        db.flush()
        print(f"  Usuario [{u.id:02d}] {u.nombre:<25} email: {u.email:<32} pass: {password}")
        usuarios.append(u)
    return usuarios

def crear_productos(db: Session, usuarios, n_por_usuario: int = 4):
    total = 0
    for user in usuarios:
        for _ in range(n_por_usuario):
            categoria = fake.random_element(CATEGORIAS)
            p = Producto(
                nombre=f"{categoria} — {fake.word().capitalize()} {fake.word().capitalize()}",
                descripcion=fake.sentence(nb_words=10),
                precio=round(fake.pyfloat(min_value=5, max_value=999, right_digits=2), 2),
                stock=fake.random_int(min=0, max=200),
                activo=True,
                owner_id=user.id,
            )
            db.add(p)
            total += 1
    db.flush()
    print(f"  {total} productos creados")

def main():
    print("\nSeeding base de datos...\n")
    crear_tablas()
    db = SessionLocal()
    try:
        print("\n── Usuarios ─────────────────────────────────────────────────────────")
        admin = crear_admin(db)
        usuarios = crear_usuarios(db, n=8)
        todos = [admin] + usuarios

        print("\n── Productos ────────────────────────────────────────────────────────")
        crear_productos(db, usuarios, n_por_usuario=4)

        db.commit()
        print(f"\nSeed completado: {len(todos)} usuarios · {len(usuarios)*4} productos")
        print(f"BD guardada en: lab_modulo3.db\n")
    except Exception as e:
        db.rollback()
        print(f"Error: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    main()

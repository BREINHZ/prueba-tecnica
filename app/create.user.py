from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.core.security import hash_password # O donde tengas tu funcion de hash
from app.models.user import User # Asegúrate de tener un modelo de Usuario

def create_test_user():
    db = SessionLocal()
    try:
        # 1. Datos del usuario
        username = "admin"
        plain_password = "admin123"
        
        # 2. Ciframos la contraseña
        hashed = hash_password(plain_password)
        
        # 3. Creamos el objeto (ajusta los campos según tu modelo User)
        new_user = User(
            username=username,
            hashed_password=hashed,
            email="admin@example.com"
        )
        
        db.add(new_user)
        db.commit()
        print(f"Usuario '{username}' creado exitosamente.")
    except Exception as e:
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_test_user()
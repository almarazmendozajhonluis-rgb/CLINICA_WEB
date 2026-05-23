from app import create_app, db
from app.models import Usuario

app = create_app()

with app.app_context():
    u = Usuario(username="admin", email="admin@admin.com")
    u.set_password("1234")

    db.session.add(u)
    db.session.commit()

print("ADMIN CREADO")
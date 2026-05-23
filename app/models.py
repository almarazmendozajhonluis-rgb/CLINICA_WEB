from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash


class Usuario(UserMixin, db.Model):
    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True
    )

    password_hash = db.Column(
        db.String(255)
    )

    rol = db.Column(
        db.String(20),
        default='usuario'
    )

    def set_password(self, password):
        self.password_hash = \
            generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(
            self.password_hash,
            password
        )


class Medico(db.Model):
    __tablename__ = 'medicos'

    id_medico = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    especialidad = db.Column(
        db.String(100),
        nullable=False
    )

    telefono = db.Column(
        db.String(20)
    )

    correo = db.Column(
        db.String(100)
    )


class Paciente(db.Model):
    __tablename__ = 'pacientes'

    id_paciente = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    edad = db.Column(
        db.Integer
    )

    direccion = db.Column(
        db.String(200)
    )

    telefono = db.Column(
        db.String(20)
    )


class Consulta(db.Model):
    __tablename__ = 'consultas'

    id_consulta = db.Column(
        db.Integer,
        primary_key=True
    )

    fecha = db.Column(
        db.String(50)
    )

    diagnostico = db.Column(
        db.Text
    )

    tratamiento = db.Column(
        db.Text
    )

    id_medico = db.Column(
        db.Integer,
        db.ForeignKey(
            'medicos.id_medico'
        )
    )

    id_paciente = db.Column(
        db.Integer,
        db.ForeignKey(
            'pacientes.id_paciente'
        )
    )

    medico = db.relationship(
        'Medico'
    )

    paciente = db.relationship(
        'Paciente'
    )
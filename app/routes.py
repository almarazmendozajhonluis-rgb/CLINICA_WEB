from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from app import db
from app.models import Medico
from app.models import Paciente
from app.models import Consulta

from flask_login import login_user, logout_user, login_required, current_user
from app.models import Usuario
from werkzeug.security import generate_password_hash, check_password_hash

main = Blueprint(
    'main',
    __name__
)


# ==========================
# DASHBOARD
# ==========================

@main.route('/')
@login_required
def home():
    return render_template(
        'dashboard.html'
    )


# ==========================
# MEDICOS
# ==========================

@main.route('/medicos')
@login_required
def medicos():

    lista_medicos = Medico.query.all()

    return render_template(
        'medicos.html',
        medicos=lista_medicos
    )


@main.route('/crear_medico',
            methods=['GET', 'POST'])
@login_required
def crear_medico():

    if request.method == 'POST':

        nuevo = Medico(
            nombre=request.form['nombre'],
            especialidad=request.form[
                'especialidad'
            ],
            telefono=request.form[
                'telefono'
            ],
            correo=request.form[
                'correo'
            ]
        )

        db.session.add(nuevo)
        db.session.commit()

        return redirect(
            url_for('main.medicos')
        )

    return render_template(
        'crear_medico.html'
    )


@main.route('/editar_medico/<int:id>')
@login_required
def editar_medico(id):

    medico = Medico.query.get_or_404(id)

    return render_template(
        'editar_medico.html',
        medico=medico
    )


@main.route(
    '/actualizar_medico/<int:id>',
    methods=['POST']
)
@login_required
def actualizar_medico(id):

    medico = Medico.query.get_or_404(id)

    medico.nombre = request.form[
        'nombre'
    ]

    medico.especialidad = request.form[
        'especialidad'
    ]

    medico.telefono = request.form[
        'telefono'
    ]

    medico.correo = request.form[
        'correo'
    ]

    db.session.commit()

    return redirect(
        url_for('main.medicos')
    )


@main.route('/eliminar_medico/<int:id>')
@login_required
def eliminar_medico(id):

    medico = Medico.query.get_or_404(id)

    db.session.delete(medico)
    db.session.commit()

    return redirect(
        url_for('main.medicos')
    )


# ==========================
# PACIENTES
# ==========================

@main.route('/pacientes')
@login_required
def pacientes():

    lista_pacientes = Paciente.query.all()

    return render_template(
        'pacientes.html',
        pacientes=lista_pacientes
    )


@main.route(
    '/crear_paciente',
    methods=['GET', 'POST']
)
@login_required
def crear_paciente():

    if request.method == 'POST':

        nuevo = Paciente(
            nombre=request.form[
                'nombre'
            ],
            edad=request.form[
                'edad'
            ],
            direccion=request.form[
                'direccion'
            ],
            telefono=request.form[
                'telefono'
            ]
        )

        db.session.add(nuevo)
        db.session.commit()

        return redirect(
            url_for(
                'main.pacientes'
            )
        )

    return render_template(
        'crear_paciente.html'
    )


@main.route(
    '/editar_paciente/<int:id>'
)
@login_required
def editar_paciente(id):

    paciente = Paciente.query.get_or_404(id)

    return render_template(
        'editar_paciente.html',
        paciente=paciente
    )


@main.route(
    '/actualizar_paciente/<int:id>',
    methods=['POST']
)
@login_required
def actualizar_paciente(id):

    paciente = Paciente.query.get_or_404(id)

    paciente.nombre = request.form[
        'nombre'
    ]

    paciente.edad = request.form[
        'edad'
    ]

    paciente.direccion = request.form[
        'direccion'
    ]

    paciente.telefono = request.form[
        'telefono'
    ]

    db.session.commit()

    return redirect(
        url_for(
            'main.pacientes'
        )
    )


@main.route(
    '/eliminar_paciente/<int:id>'
)
@login_required
def eliminar_paciente(id):

    paciente = Paciente.query.get_or_404(id)

    db.session.delete(
        paciente
    )

    db.session.commit()

    return redirect(
        url_for(
            'main.pacientes'
        )
    )

# ==========================
# CONSULTAS
# ==========================

@main.route('/consultas')
@login_required
def consultas():

    lista_consultas = Consulta.query.all()

    return render_template(
        'consultas.html',
        consultas=lista_consultas
    )


@main.route(
    '/crear_consulta',
    methods=['GET', 'POST']
)
@login_required
def crear_consulta():

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == 'POST':

        nueva = Consulta(
            fecha=request.form[
                'fecha'
            ],
            diagnostico=request.form[
                'diagnostico'
            ],
            tratamiento=request.form[
                'tratamiento'
            ],
            id_medico=request.form[
                'id_medico'
            ],
            id_paciente=request.form[
                'id_paciente'
            ]
        )

        db.session.add(
            nueva
        )

        db.session.commit()

        return redirect(
            url_for(
                'main.consultas'
            )
        )

    return render_template(
        'crear_consulta.html',
        medicos=medicos,
        pacientes=pacientes
    )


@main.route(
    '/eliminar_consulta/<int:id>'
)
@login_required
def eliminar_consulta(id):

    consulta = Consulta.query.get_or_404(id)

    db.session.delete(
        consulta
    )

    db.session.commit()

    return redirect(
        url_for(
            'main.consultas'
        )
    )

# ==========================
# HISTORIAL MÉDICO
# ==========================

@main.route('/historial')
@login_required
def historial():

    pacientes = Paciente.query.all()

    paciente_id = request.args.get(
        'paciente'
    )

    consultas = []

    if paciente_id:

        consultas = Consulta.query.filter_by(
            id_paciente=paciente_id
        ).all()

    return render_template(
        'historial.html',
        pacientes=pacientes,
        consultas=consultas
    )


# ==========================
# FILTRO POR FECHA
# ==========================

@main.route('/filtro_fecha')
@login_required
def filtro_fecha():

    fecha = request.args.get(
        'fecha'
    )

    consultas = []

    if fecha:

        consultas = Consulta.query.filter_by(
            fecha=fecha
        ).all()

    return render_template(
        'filtro_fecha.html',
        consultas=consultas
    )

# ==========================
# AUTH
# ==========================

@main.route('/login', methods=['GET', 'POST'])
def login():

    error = None

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        user = Usuario.query.filter_by(email=email).first()

        if user and user.check_password(password):

            login_user(user)
            return redirect(url_for('main.home'))

        error = "Credenciales incorrectas"

    return render_template('login.html', error=error)

@main.route('/register', methods=['GET', 'POST'])
@login_required
def register():

    if request.method == 'POST':

        user = Usuario(
            username=request.form['username'],
            email=request.form['email']
        )

        user.set_password(request.form['password'])

        db.session.add(user)
        db.session.commit()

        return redirect(url_for('main.login'))

    return render_template('register.html')


@main.route('/logout')
@login_required
def logout():

    logout_user()

    return redirect(url_for('main.login'))
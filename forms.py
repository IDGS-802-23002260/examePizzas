from flask_wtf import FlaskForm
from wtforms import StringField, RadioField, IntegerField, SubmitField, SelectMultipleField
from wtforms.validators import DataRequired, Regexp, NumberRange

class PizzaForm(FlaskForm):

    nombre = StringField(
        'Nombre',
        validators=[
            DataRequired(message="El nombre es obligatorio"),
            Regexp('^[A-Za-zÁÉÍÓÚáéíóúñÑ ]+$',
                   message="El nombre solo puede contener letras")
        ]
    )

    direccion = StringField(
        'Direccion',
        validators=[
            DataRequired(message="La direccion es obligatoria"),
            Regexp('^[A-Za-z0-9ÁÉÍÓÚáéíóúñÑ ]+$',
                   message="La direccion solo puede contener letras y numeros")
        ]
    )

    telefono = StringField(
        'Telefono',
        validators=[
            DataRequired(message="El telefono es obligatorio"),
            Regexp('^[0-9]+$',
                   message="El telefono solo puede contener numeros")
        ]
    )

    tamano = RadioField(
        'Tamaño',
        choices=[
            ('chica','Chica $40'),
            ('mediana','Mediana $80'),
            ('grande','Grande $120')
        ],
        validators=[DataRequired(message="Selecciona un tamaño")]
    )

    ingredientes = SelectMultipleField(
        'Ingredientes',
        choices=[
            ('jamon','Jamón $10'),
            ('pina','Piña $10'),
            ('champinones','Champiñones')
        ],
        validators=[DataRequired(message="Selecciona al menos un ingrediente")]
    )

    cantidad = IntegerField(
        'Numero de pizzas',
        validators=[
            DataRequired(message="Indica la cantidad"),
            NumberRange(min=1, message="Debe ser al menos 1 pizza")
        ]
    )

    agregar = SubmitField('Agregar')
    terminar = SubmitField('Terminar')
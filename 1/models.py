from peewee import Model, AutoField, CharField, FloatField, IntegerField, DateTimeField
from datetime import datetime
from db import db


class Repuesto(Model):
    id = AutoField()
    nombre = CharField()
    marca = CharField()
    modelo_auto = CharField()
    categoria = CharField()
    precio = FloatField()
    stock = IntegerField()
    fecha_ingreso = DateTimeField(default=datetime.now)
    fecha_modificado = DateTimeField(default=datetime.now)

    class Meta:
        database = db
        table_name = "repuesto"

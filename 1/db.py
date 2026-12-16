from peewee import SqliteDatabase

db = SqliteDatabase("repuestos.db")

def conectar_db() -> None:
    db.connect(reuse_if_open=True)
    db.create_tables([Repuesto])

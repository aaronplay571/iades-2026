from db import db
from models import Repuesto
from cli.menu import ejecutar_menu


def main() -> None:
    db.connect(reuse_if_open=True)
    db.create_tables([Repuesto])

    try:
        ejecutar_menu()
    finally:
        if not db.is_closed():
            db.close()


if __name__ == "__main__":
    main()

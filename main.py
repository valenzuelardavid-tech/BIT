import json

from pathlib import Path

from database.database import Database

from utils.logger import Logger


ROOT = Path(__file__).parent

logger = Logger()

CONFIG = json.load(

    open(

        ROOT / "config" / "config.json",

        encoding="utf8"

    )

)

logger.info("Iniciando BIT...")

db = Database(

    ROOT / CONFIG["database"]

)

with open(

        ROOT / "database" / "schema.sql",

        encoding="utf8"

) as f:

    db.execute_script(

        f.read()

    )

logger.info("Base de datos inicializada")

print()

print("=" * 60)

print("BIT")

print("Inicialización completada.")

print("=" * 60)

db.close()
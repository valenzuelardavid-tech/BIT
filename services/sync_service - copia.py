"""
=========================================================
BIT - Sync Service
---------------------------------------------------------
Responsabilidad:
    Sincronizar publicaciones desde los proveedores
    hacia la base de datos SQLite.

Características:
    - Lee los inversores configurados.
    - Ejecuta el Collector.
    - Detecta publicaciones nuevas.
    - Actualiza publicaciones existentes.
    - Marca publicaciones eliminadas.
    - Registra logs del proceso.
=========================================================
"""

import json
from pathlib import Path
from typing import List

from collector.collector import Collector
from database.database import Database
from models.post import Post
from utils.dates import Dates
from utils.logger import Logger


class SyncService:

    def __init__(self):

        self.logger = Logger()

        root = Path(__file__).parent.parent

        config_path = root / "config" / "config.json"

        self.config = json.load(
            open(config_path, encoding="utf8")
        )

        self.db = Database(
            root / self.config["database"]
        )

        self.collector = Collector()

	# Sincronizar tabla de inversores
    	self.sync_investors_table()

    # -------------------------------------------------

    def load_investors(self) -> List[dict]:
        """
        Carga los inversores desde investors.json.
        """

        root = Path(__file__).parent.parent

        investors_path = root / "config" / "investors.json"

        with open(investors_path, encoding="utf8") as f:

            investors = json.load(f)

        return [
            investor
            for investor in investors
            if investor.get("enabled", False)
        ]

    # --------NUEVO-----------------------------------------
def sync_investors_table(self) -> None:
    """
    Inserta o actualiza los inversores configurados
    en la tabla investors.
    """

    investors = self.load_investors()

    for investor in investors:

        exists = self.db.fetchone(
            """
            SELECT id
            FROM investors
            WHERE id = ?
            """,
            (investor["id"],)
        )

        if exists:

            self.db.execute(
                """
                UPDATE investors
                SET name = ?,
                    platform = ?,
                    username = ?,
                    enabled = ?
                WHERE id = ?
                """,
                (
                    investor["name"],
                    investor["platform"],
                    investor["username"],
                    1 if investor.get("enabled", True) else 0,
                    investor["id"]
                )
            )

        else:

            self.db.execute(
                """
                INSERT INTO investors (
                    id,
                    name,
                    platform,
                    username,
                    enabled
                ) VALUES (?, ?, ?, ?, ?)
                """,
                (
                    investor["id"],
                    investor["name"],
                    investor["platform"],
                    investor["username"],
                    1 if investor.get("enabled", True) else 0
                )
            )

    self.logger.info(
        f"Tabla investors sincronizada: {len(investors)} inversores"
    )

    # -------------------------------------------------

    def post_exists(
        self,
        platform_post_id: str
    ) -> bool:
        """
        Verifica si una publicación ya existe.
        """

        result = self.db.fetchone(
            """
            SELECT id
            FROM posts
            WHERE platform_post_id = ?
            """,
            (platform_post_id,)
        )

        return result is not None

    # -------------------------------------------------

    def save_post(
        self,
        investor_id: int,
        post: Post
    ) -> None:
        """
        Guarda una publicación nueva.
        """

        self.db.execute(
            """
            INSERT INTO posts (
                investor_id,
                platform_post_id,
                posted_at,
                downloaded_at,
                text,
                url,
                language,
                likes,
                reposts,
                replies,
                views,
                hash,
                deleted,
                last_seen
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                investor_id,
                post.platform_post_id,
                post.posted_at,
                post.downloaded_at,
                post.text,
                post.url,
                post.language,
                post.likes,
                post.reposts,
                post.replies,
                post.views,
                post.hash,
                0,
                Dates.now()
            )
        )

    # -------------------------------------------------

    def update_post(
        self,
        post: Post
    ) -> None:
        """
        Actualiza una publicación existente.
        """

        self.db.execute(
            """
            UPDATE posts
            SET last_seen = ?,
                deleted = 0
            WHERE platform_post_id = ?
            """,
            (
                Dates.now(),
                post.platform_post_id
            )
        )

    # -------------------------------------------------

    def sync_investor(
        self,
        investor: dict
    ) -> None:
        """
        Sincroniza un inversor específico.
        """

        self.logger.info(
            f"Sincronizando: {investor['name']}"
        )

        posts = self.collector.collect_x_posts(
            investor["username"]
        )

        new_posts = 0

        updated_posts = 0

        for post in posts:

            if self.post_exists(post.platform_post_id):

                self.update_post(post)

                updated_posts += 1

            else:

                self.save_post(investor["id"], post)

                new_posts += 1

        self.logger.info(
            f"{investor['name']}: "
            f"{new_posts} nuevas, "
            f"{updated_posts} actualizadas"
        )

    # -------------------------------------------------

    def sync_all(self) -> None:
        """
        Sincroniza todos los inversores activos.
        """

        investors = self.load_investors()

        self.logger.info(
            f"Iniciando sincronización de {len(investors)} inversores"
        )

        for investor in investors:

            try:

                self.sync_investor(investor)

            except Exception as e:

                self.logger.error(
                    f"Error con {investor['name']}: {e}"
                )

        self.logger.info(
            "Sincronización finalizada"
        )

    # -------------------------------------------------

    def close(self) -> None:
        """
        Cierra la conexión a la base de datos.
        """

        self.db.close()
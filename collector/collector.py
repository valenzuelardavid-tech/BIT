"""
=========================================================
BIT - Collector
---------------------------------------------------------
Responsabilidad:
    Coordinar los proveedores y obtener publicaciones
    desde distintas fuentes (X, Reddit, etc.).

Características:
    - Inicializa el proveedor correcto.
    - Ejecuta login automáticamente.
    - Obtiene publicaciones.
    - Cierra recursos al finalizar.
    - Registra logs del proceso.
=========================================================
"""

from typing import List

from collector.providers.x_provider import XProvider
from models.post import Post
from utils.logger import Logger


class Collector:

    def __init__(self):

        self.logger = Logger()

    # -------------------------------------------------

    def collect_x_posts(
        self,
        username: str
    ) -> List[Post]:
        """
        Obtiene publicaciones desde X.

        Parameters
        ----------
        username : str
            Usuario de X a consultar.

        Returns
        -------
        List[Post]
            Lista de publicaciones obtenidas.
        """

        provider = XProvider(username)

        try:

            self.logger.info(
                f"Iniciando recolección de X: {username}"
            )

            if not provider.login():

                self.logger.error(
                    "No fue posible iniciar sesión en X"
                )

                return []

            posts = provider.collect()

            self.logger.info(
                f"Publicaciones recolectadas: {len(posts)}"
            )

            return posts

        except Exception as e:

            self.logger.error(
                f"Error en Collector: {e}"
            )

            return []

        finally:

            provider.logout()
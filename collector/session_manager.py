"""
===========================================================
BIT - Session Manager
-----------------------------------------------------------
Responsabilidad:

Administrar la sesión del navegador para Playwright.

Funciones:

- Crear la carpeta de sesión.
- Verificar si existe una sesión.
- Obtener la ruta del archivo de sesión.
- Eliminar sesiones dañadas.
- Preparado para múltiples proveedores.

Autor:
Proyecto BIT
===========================================================
"""

from pathlib import Path
from typing import Optional


class SessionManager:
    """
    Administra las sesiones persistentes del navegador.

    Cada proveedor tendrá su propio archivo de sesión.

    Ejemplo:

        data/sessions/x.json
        data/sessions/reddit.json
        data/sessions/sec.json
    """

    def __init__(self, base_folder: str = "data/sessions"):

        self.base_folder = Path(base_folder)

        self.base_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    # -----------------------------------------------------

    def get_session_file(
        self,
        provider: str
    ) -> Path:
        """
        Retorna la ruta del archivo
        correspondiente al proveedor.
        """

        return self.base_folder / f"{provider}.json"

    # -----------------------------------------------------

    def exists(
        self,
        provider: str
    ) -> bool:
        """
        Indica si existe una sesión.
        """

        return self.get_session_file(provider).exists()

    # -----------------------------------------------------

    def delete(
        self,
        provider: str
    ) -> bool:
        """
        Elimina una sesión.
        """

        session = self.get_session_file(provider)

        if session.exists():

            session.unlink()

            return True

        return False

    # -----------------------------------------------------

    def create_folder(self):

        self.base_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    # -----------------------------------------------------

    def get_path(
        self,
        provider: str
    ) -> str:
        """
        Retorna la ruta como string.
        """

        return str(
            self.get_session_file(provider)
        )

    # -----------------------------------------------------

    def clear_all(self):
        """
        Elimina todas las sesiones.
        """

        for file in self.base_folder.glob("*.json"):

            try:

                file.unlink()

            except Exception:

                pass

    # -----------------------------------------------------

    def providers(self):

        """
        Lista las sesiones existentes.
        """

        return [
            file.stem
            for file in self.base_folder.glob("*.json")
        ]

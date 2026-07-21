"""
BIT - BaseProvider

Clase abstracta para cualquier proveedor de publicaciones.

Todos los proveedores (X, Reddit, SEC, etc.) deberán implementar
esta interfaz para mantener una arquitectura consistente.
"""

from abc import ABC, abstractmethod
from typing import List

from models.post import Post


class BaseProvider(ABC):
    """
    Interfaz base para proveedores de publicaciones.
    """

    @abstractmethod
    def login(self) -> bool:
        """
        Inicia sesión en el proveedor.

        Returns
        -------
        bool
            True si el login fue exitoso.
        """
        pass

    @abstractmethod
    def logout(self) -> None:
        """
        Cierra sesión en el proveedor.
        """
        pass

    @abstractmethod
    def collect(self) -> List[Post]:
        """
        Obtiene publicaciones desde el proveedor.

        Returns
        -------
        List[Post]
            Lista de publicaciones obtenidas.
        """
        pass

    @abstractmethod
    def is_logged(self) -> bool:
        """
        Indica si existe una sesión activa.

        Returns
        -------
        bool
            True si la sesión está activa.
        """
        pass
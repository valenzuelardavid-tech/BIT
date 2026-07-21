
BIT
BaseProvider

Clase abstracta para cualquier proveedor de publicaciones.

Ejemplos

- X (Twitter)
- Reddit
- SEC
- Yahoo News

Todos deberán implementar esta interfaz.


from abc import ABC, abstractmethod
from typing import List

from models.post import Post


class BaseProvider(ABC)

    @abstractmethod
    def login(self) - bool
        
        Inicia sesión.

        Returns
        -------
        bool
            True si el login fue exitoso.
        
        pass

    @abstractmethod
    def logout(self) - None
        
        Cierra sesión.
        
        pass

    @abstractmethod
    def collect(self) - List[Post]
        
        Obtiene publicaciones.

        Returns
        -------
        List[Post]
        
        pass

    @abstractmethod
    def is_logged(self) - bool
        
        Indica si existe una sesión activa.
        
        pass
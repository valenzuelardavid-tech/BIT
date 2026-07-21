"""
=========================================================
BIT - X Provider
---------------------------------------------------------
Responsabilidad:
    Obtener publicaciones de X (Twitter) utilizando
    Playwright y un perfil persistente de Chromium.

Características:
    - Reutiliza la sesión iniciada en X.
    - Navega al perfil configurado.
    - Extrae las publicaciones visibles.
    - Convierte los datos en objetos Post.
    - Maneja errores y logs.
=========================================================
"""

from typing import List
from playwright.sync_api import TimeoutError

from collector.browser_manager import BrowserManager
from collector.providers.base_provider import BaseProvider
from models.post import Post
from utils.hash_utils import HashUtils
from utils.dates import Dates
from utils.logger import Logger


class XProvider(BaseProvider):

    def __init__(self, username: str):

        self.username = username

        self.browser = BrowserManager()

        self.page = None

        self.logger = Logger()

    # -------------------------------------------------

    def login(self) -> bool:
        """
        Abre X y reutiliza la sesión existente.
        Si no hay sesión iniciada, el usuario deberá
        iniciar sesión manualmente la primera vez.
        """

        try:

            context = self.browser.start()

            self.page = self.browser.page()

            self.page.goto(
                "https://x.com",
                wait_until="domcontentloaded"
            )

            self.logger.info(
                "Navegador iniciado para X"
            )

            return True

        except Exception as e:

            self.logger.error(
                f"Error al iniciar X: {e}"
            )

            return False

    # -------------------------------------------------

    def logout(self) -> None:
        """
        Cierra el navegador.
        """

        self.browser.stop()

    # -------------------------------------------------

    def is_logged(self) -> bool:
        """
        Verifica si la sesión está activa.
        """

        try:

            self.page.goto(
                "https://x.com/home",
                wait_until="domcontentloaded"
            )

            return "login" not in self.page.url

        except Exception:

            return False

    # -------------------------------------------------

    def collect(self) -> List[Post]:
        """
        Obtiene las publicaciones visibles del perfil.
        """

        posts: List[Post] = []

        try:

            profile_url = f"https://x.com/{self.username}"

            self.page.goto(
                profile_url,
                wait_until="networkidle"
            )

            self.logger.info(
                f"Leyendo perfil: {self.username}"
            )

            self.page.wait_for_selector(
                "article",
                timeout=10000
            )

            articles = self.page.locator("article").all()

            for article in articles:

                try:

                    text = ""

                    tweet_text = article.locator(
                        "div[data-testid='tweetText']"
                    )

                    if tweet_text.count() > 0:

                        text = tweet_text.first.inner_text()

                    link = article.locator("a[href*='/status/']")

                    if link.count() == 0:

                        continue

                    href = link.first.get_attribute("href")

                    if not href:

                        continue

                    post_id = href.split("/status/")[-1]

                    # Obtener fecha real de publicación
                    posted_at = ""

                    try:
                        time_element = article.locator("time")

                        if time_element.count() > 0:
                            posted_at = time_element.first.get_attribute("datetime") or ""

                            # Verificar que la fecha tenga formato válido
                            if "T" not in posted_at:
                                posted_at = ""

                    except Exception:
                       posted_at = ""

                    post = Post(

                        platform_post_id=post_id,

                        posted_at=posted_at,

                        downloaded_at=Dates.now(),

                        text=text,

                        url=f"https://x.com{href}",

                        hash=HashUtils.sha256(text),

                        last_seen=Dates.now()

                    )

                    posts.append(post)

                except Exception as e:

                    self.logger.warning(
                        f"Error leyendo publicación: {e}"
                    )

                    continue

            self.logger.info(
                f"Publicaciones obtenidas: {len(posts)}"
            )

            return posts

        except TimeoutError:

            self.logger.error(
                "Timeout al cargar el perfil de X"
            )

            return []

        except Exception as e:

            self.logger.error(
                f"Error al obtener publicaciones: {e}"
            )

            return []
"""
=========================================================
BIT
Browser Manager
---------------------------------------------------------

Responsabilidad:

Administrar Playwright y Chromium.

Esta clase será utilizada por todos los proveedores.

Actualmente:

- X
- Reddit (futuro)
- SEC (futuro)

=========================================================
"""

from pathlib import Path

from playwright.sync_api import (
    sync_playwright,
    BrowserContext
)


class BrowserManager:

    def __init__(self):

        self.playwright = None

        self.context: BrowserContext | None = None

        self.profile = Path(
            "data/browser"
        )

        self.profile.mkdir(
            parents=True,
            exist_ok=True
        )

    # -------------------------------------------------

    def start(self):

        if self.context:

            return self.context

        self.playwright = sync_playwright().start()

        self.context = self.playwright.chromium.launch_persistent_context(

            user_data_dir=str(self.profile),

            headless=False,

            viewport={
                "width": 1400,
                "height": 900
            },

            accept_downloads=True,

            locale="es-CL"
        )

        return self.context

    # -------------------------------------------------

    def page(self):

        if not self.context:

            self.start()

        if len(self.context.pages):

            return self.context.pages[0]

        return self.context.new_page()

    # -------------------------------------------------

    def stop(self):

        if self.context:

            self.context.close()

            self.context = None

        if self.playwright:

            self.playwright.stop()

            self.playwright = None
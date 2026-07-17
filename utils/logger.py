import logging

from pathlib import Path


class Logger:

    def __init__(self):

        Path("logs").mkdir(

            exist_ok=True

        )

        self.logger = logging.getLogger("BIT")

        self.logger.setLevel(logging.INFO)

        formatter = logging.Formatter(

            "%(asctime)s | %(levelname)s | %(message)s"

        )

        file_handler = logging.FileHandler(

            "logs/bit.log",

            encoding="utf8"

        )

        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()

        console_handler.setFormatter(formatter)

        self.logger.handlers.clear()

        self.logger.addHandler(file_handler)

        self.logger.addHandler(console_handler)

    def info(self, message):

        self.logger.info(message)

    def warning(self, message):

        self.logger.warning(message)

    def error(self, message):

        self.logger.error(message)
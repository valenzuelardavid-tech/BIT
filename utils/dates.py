from datetime import datetime


class Dates:

    @staticmethod
    def now():

        return datetime.utcnow().strftime(

            "%Y-%m-%d %H:%M:%S"

        )
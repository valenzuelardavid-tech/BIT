import hashlib


class HashUtils:

    @staticmethod
    def sha256(text):

        if text is None:

            text = ""

        return hashlib.sha256(

            text.encode("utf8")

        ).hexdigest()
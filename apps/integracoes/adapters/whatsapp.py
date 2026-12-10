"""Adapter REAL da API oficial do WhatsApp Business. TODO."""


class WhatsAppCloud:
    def __init__(self, token: str, phone_number_id: str) -> None:
        self.token = token
        self.phone_number_id = phone_number_id

    def enviar(self, celular: str, texto: str) -> None:
        raise NotImplementedError

from abc import ABC, abstractmethod


class Notificador(ABC):
    @abstractmethod
    def enviar(self, mensaje: str, destino: str) -> bool:
        pass


class EmailService:
    def send_email(self, to: str, subject: str, body: str) -> dict:
        print(f"Email a: {to} - Asunto: {subject}")
        return {"sent": True}

class SMSService:
    def send_sms(self, number: str, text: str) -> bool:
        print(f"SMS a: {number} - Texto: {text}")
        return True


class AdaptadorEmail(Notificador):
    def __init__(self, email_service: EmailService):
        self.email = email_service
    
    def enviar(self, mensaje: str, destino: str) -> bool:
        resultado = self.email.send_email(destino, "Notificación", mensaje)
        return resultado["sent"]

class AdaptadorSMS(Notificador):
    def __init__(self, sms_service: SMSService):
        self.sms = sms_service
    
    def enviar(self, mensaje: str, destino: str) -> bool:
        return self.sms.send_sms(destino, mensaje)


class SistemaAlertas:
    def __init__(self, notificador: Notificador):
        self.notificador = notificador
    
    def alerta(self, mensaje: str, usuario: str):
        if self.notificador.enviar(mensaje, usuario):
            print(" Alerta enviada")
        else:
            print(" Error enviando alerta")

# Uso
email_service = EmailService()
sms_service = SMSService()

alertas_email = SistemaAlertas(AdaptadorEmail(email_service))
alertas_sms = SistemaAlertas(AdaptadorSMS(sms_service))

alertas_email.alerta("Su pedido está listo", "brigite@email.com")
alertas_sms.alerta("Código de verificación: 1234", "+593991234567")
from abc import ABC, abstractmethod


class ProcesadorPagos(ABC):
    @abstractmethod
    def procesar_pago(self, monto: float, moneda: str) -> bool:
        pass

class PayPalSDK:
    def create_payment(self, amount: float, currency_code: str) -> dict:
        print(f"PayPal: Procesando pago de {amount} {currency_code}")
        return {"state": "approved", "id": "pay_123"}
    
    def execute_payment(self, payment_id: str) -> bool:
        return True

class StripeAPI:
    def charge(self, amount_cents: int, currency: str) -> dict:
        print(f"Stripe: Cobrando {amount_cents/100:.2f} {currency}")
        return {"status": "succeeded", "id": "ch_123"}

class MercadoPagoClient:
    def create_payment(self, transaction_amount: float, currency_id: str) -> dict:
        print(f"MercadoPago: Procesando {transaction_amount} {currency_id}")
        return {"status": "approved", "payment_id": "mp_123"}


class AdaptadorPayPal(ProcesadorPagos):
    def __init__(self, paypal: PayPalSDK):
        self.paypal = paypal
    
    def procesar_pago(self, monto: float, moneda: str) -> bool:
        resultado = self.paypal.create_payment(monto, moneda)
        return resultado["state"] == "approved"

class AdaptadorStripe(ProcesadorPagos):
    def __init__(self, stripe: StripeAPI):
        self.stripe = stripe
    
    def procesar_pago(self, monto: float, moneda: str) -> bool:
        resultado = self.stripe.charge(int(monto * 100), moneda)
        return resultado["status"] == "succeeded"

class AdaptadorMercadoPago(ProcesadorPagos):
    def __init__(self, mercadopago: MercadoPagoClient):
        self.mp = mercadopago
    
    def procesar_pago(self, monto: float, moneda: str) -> bool:
        resultado = self.mp.create_payment(monto, moneda)
        return resultado["status"] == "approved"


class TiendaOnline:
    def __init__(self, procesador: ProcesadorPagos, nombre: str):
        self.procesador = procesador
        self.nombre = nombre
    
    def comprar_producto(self, producto: str, precio: float):
        print(f"\n {self.nombre}: Comprando {producto} - ${precio}")
        if self.procesador.procesar_pago(precio, "USD"):
            print(" Pago exitoso!")
            return True
        else:
            print(" Pago rechazado")
            return False


paypal = PayPalSDK()
stripe = StripeAPI()
mercadopago = MercadoPagoClient()

tienda_paypal = TiendaOnline(AdaptadorPayPal(paypal), "Tienda PayPal")
tienda_stripe = TiendaOnline(AdaptadorStripe(stripe), "Tienda Stripe")
tienda_mp = TiendaOnline(AdaptadorMercadoPago(mercadopago), "Tienda MercadoPago")

tienda_paypal.comprar_producto("Laptop", 999.99)
tienda_stripe.comprar_producto("Mouse", 25.50)
tienda_mp.comprar_producto("Teclado", 45.75)
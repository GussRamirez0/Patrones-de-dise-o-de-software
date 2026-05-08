"""
Patrón de Diseño: ADAPTER
Categoría: Estructural

Funciona como un traductor entre dos interfaces incompatibles.
Envuelve una clase existente para que ofrezca la interfaz que
nuestro código espera.
"""

from abc import ABC, abstractmethod


# ---------- Interfaz que espera nuestro sistema ----------
class ProcesadorPagos(ABC):
    @abstractmethod
    def pagar(self, monto: float) -> bool:
        pass


# ---------- Librería externa "antigua" con interfaz diferente ----------
class ApiPayPalLegacy:
    """Esta API trabaja en centavos (enteros) y devuelve un dict."""
    def make_payment(self, amount_in_cents: int, currency: str = "USD") -> dict:
        print(f"  PayPal API: cobrando {amount_in_cents} centavos {currency}")
        return {"status": "ok", "transaction_id": "PP-12345"}


# ---------- Adapter para PayPal ----------
class AdaptadorPayPal(ProcesadorPagos):
    def __init__(self, api_paypal: ApiPayPalLegacy):
        self._api = api_paypal

    def pagar(self, monto: float) -> bool:
        # Traducción: nuestro sistema usa floats en dólares,
        # la API legacy usa enteros en centavos
        centavos = int(monto * 100)
        respuesta = self._api.make_payment(centavos, "USD")
        return respuesta["status"] == "ok"


# ---------- Otra librería externa con interfaz distinta ----------
class StripeSDK:
    """Esta SDK usa floats directamente y devuelve un booleano."""
    def charge(self, amount_dollars: float, description: str) -> bool:
        print(f"  Stripe SDK: cargando ${amount_dollars} - {description}")
        return True


# ---------- Adapter para Stripe ----------
class AdaptadorStripe(ProcesadorPagos):
    def __init__(self, sdk: StripeSDK):
        self._sdk = sdk

    def pagar(self, monto: float) -> bool:
        return self._sdk.charge(monto, "Pago de matrícula")


# ---------- Cliente — no sabe ni le importa la diferencia ----------
def cobrar_matricula(procesador: ProcesadorPagos, monto: float) -> None:
    if procesador.pagar(monto):
        print("  ✓ Pago realizado con éxito\n")
    else:
        print("  ✗ Pago rechazado\n")


# ---------- Uso ----------
if __name__ == "__main__":
    print("=== Patrón Adapter ===\n")

    print("Cobrando con PayPal:")
    cobrar_matricula(AdaptadorPayPal(ApiPayPalLegacy()), 250.0)

    print("Cobrando con Stripe:")
    cobrar_matricula(AdaptadorStripe(StripeSDK()), 250.0)

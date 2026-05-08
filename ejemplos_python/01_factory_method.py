"""
Patrón de Diseño: FACTORY METHOD
Categoría: Creacional

Define una interfaz para crear objetos, pero permite que las subclases
decidan qué clase concreta instanciar.
"""

from abc import ABC, abstractmethod


# ---------- Producto abstracto ----------
class Notificacion(ABC):
    @abstractmethod
    def enviar(self, mensaje: str) -> None:
        pass


# ---------- Productos concretos ----------
class NotificacionEmail(Notificacion):
    def enviar(self, mensaje: str) -> None:
        print(f"[EMAIL] Enviando: {mensaje}")


class NotificacionSMS(Notificacion):
    def enviar(self, mensaje: str) -> None:
        print(f"[SMS] Enviando: {mensaje}")


class NotificacionPush(Notificacion):
    def enviar(self, mensaje: str) -> None:
        print(f"[PUSH] Enviando: {mensaje}")


# ---------- Creador (con el Factory Method) ----------
class CanalNotificacion(ABC):
    @abstractmethod
    def crear_notificacion(self) -> Notificacion:
        """Factory Method: las subclases deciden qué crear."""
        pass

    def notificar(self, mensaje: str) -> None:
        notificacion = self.crear_notificacion()
        notificacion.enviar(mensaje)


# ---------- Creadores concretos ----------
class CanalEmail(CanalNotificacion):
    def crear_notificacion(self) -> Notificacion:
        return NotificacionEmail()


class CanalSMS(CanalNotificacion):
    def crear_notificacion(self) -> Notificacion:
        return NotificacionSMS()


class CanalPush(CanalNotificacion):
    def crear_notificacion(self) -> Notificacion:
        return NotificacionPush()


# ---------- Uso ----------
if __name__ == "__main__":
    print("=== Patrón Factory Method ===\n")

    canal_email = CanalEmail()
    canal_email.notificar("Tu nota fue publicada")

    canal_sms = CanalSMS()
    canal_sms.notificar("Recordatorio: pago pendiente")

    canal_push = CanalPush()
    canal_push.notificar("Nueva tarea asignada")

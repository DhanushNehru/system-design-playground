"""Idempotency keys: a double-clicked "Pay" button charges only once."""
from typing import Dict


class PaymentService:
    def __init__(self) -> None:
        self.balance = 100
        self._seen: Dict[str, str] = {}  # idempotency key -> saved response

    def pay(self, idempotency_key: str, amount: int) -> str:
        if idempotency_key in self._seen:
            return self._seen[idempotency_key]  # replay the first answer, do nothing new
        self.balance -= amount
        response = f"charged {amount}, balance {self.balance}"
        self._seen[idempotency_key] = response
        return response


if __name__ == "__main__":
    print("Without a key, a retry would charge twice. With a key:")
    svc = PaymentService()
    print(" click 1:", svc.pay("order-42-attempt", 30))
    print(" click 2:", svc.pay("order-42-attempt", 30), "(same key, same result)")
    print(" balance:", svc.balance, "(charged once)")
    print(" new order:", svc.pay("order-43-attempt", 30))

from dataclasses import dataclass
from typing import Dict

@dataclass
class MatchResult:
    purchase_order: str
    received_qty: int
    invoiced_qty: int
    expected_total: float
    invoiced_total: float
    status: str

class Matcher:
    def __init__(self): self.orders: Dict[str, dict] = {}
    def add_order(self, order_id, qty, unit_price):
        if order_id in self.orders or qty < 1 or unit_price < 0: return False
        self.orders[order_id]={"qty":qty,"unit_price":unit_price,"received":0,"invoiced":0,"invoice_total":0.0}
        return True
    def receive(self, order_id, qty):
        if order_id not in self.orders or qty < 0: return False
        self.orders[order_id]["received"] += qty; return True
    def invoice(self, order_id, qty, total):
        if order_id not in self.orders or qty < 0 or total < 0: return False
        self.orders[order_id]["invoiced"] += qty; self.orders[order_id]["invoice_total"] += total; return True
    def match(self, order_id):
        o=self.orders[order_id]; expected=o["qty"]*o["unit_price"]; ok=o["received"]==o["invoiced"] and o["received"]<=o["qty"] and abs(expected-o["invoice_total"])<0.01
        return MatchResult(order_id,o["received"],o["invoiced"],expected,o["invoice_total"],"MATCHED" if ok else "DISCREPANCY")

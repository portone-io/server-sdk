from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceItemFormCustom:
    """임의 항목으로 청구
    """
    """수동 청구 항목 입력
    """
    name: str
    """항목명
    """
    unit_price: int
    """단가
    (int64)
    """
    quantity: int
    """수량
    (int32)
    """


def _serialize_subscription_invoice_item_form_custom(obj: SubscriptionInvoiceItemFormCustom) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "CUSTOM"
    entity["name"] = obj.name
    entity["unitPrice"] = obj.unit_price
    entity["quantity"] = obj.quantity
    return entity


def _deserialize_subscription_invoice_item_form_custom(obj: Any) -> SubscriptionInvoiceItemFormCustom:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "CUSTOM":
        raise ValueError("Expected 'CUSTOM' for type")
    if "name" not in obj:
        raise KeyError("Missing required field 'name'")
    name = obj["name"]
    if not isinstance(name, str):
        raise ValueError("Expected str for name")
    if "unitPrice" not in obj:
        raise KeyError("Missing required field 'unitPrice'")
    unit_price = obj["unitPrice"]
    if not isinstance(unit_price, int):
        raise ValueError("Expected int for unit_price")
    if "quantity" not in obj:
        raise KeyError("Missing required field 'quantity'")
    quantity = obj["quantity"]
    if not isinstance(quantity, int):
        raise ValueError("Expected int for quantity")
    return SubscriptionInvoiceItemFormCustom(name, unit_price, quantity)

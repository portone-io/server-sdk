from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionItem:
    """구독 항목
    """
    product_id: str
    """상품 아이디
    """
    quantity: int
    """수량
    (int32)
    """


def _serialize_subscription_item(obj: SubscriptionItem) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["productId"] = obj.product_id
    entity["quantity"] = obj.quantity
    return entity


def _deserialize_subscription_item(obj: Any) -> SubscriptionItem:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "productId" not in obj:
        raise KeyError("Missing required field 'productId'")
    product_id = obj["productId"]
    if not isinstance(product_id, str):
        raise ValueError("Expected str for product_id")
    if "quantity" not in obj:
        raise KeyError("Missing required field 'quantity'")
    quantity = obj["quantity"]
    if not isinstance(quantity, int):
        raise ValueError("Expected int for quantity")
    return SubscriptionItem(product_id, quantity)

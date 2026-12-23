from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceItemFormProduct:
    """등록된 상품으로 청구
    """
    """수동 청구 항목 입력
    """
    product_id: str
    """상품 아이디
    """
    quantity: int
    """수량
    (int32)
    """


def _serialize_subscription_invoice_item_form_product(obj: SubscriptionInvoiceItemFormProduct) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "PRODUCT"
    entity["productId"] = obj.product_id
    entity["quantity"] = obj.quantity
    return entity


def _deserialize_subscription_invoice_item_form_product(obj: Any) -> SubscriptionInvoiceItemFormProduct:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "PRODUCT":
        raise ValueError("Expected 'PRODUCT' for type")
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
    return SubscriptionInvoiceItemFormProduct(product_id, quantity)

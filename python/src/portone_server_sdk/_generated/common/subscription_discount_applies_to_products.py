from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionDiscountAppliesToProducts:
    """지정한 상품 항목에만 적용
    """
    """구독 할인 적용 범위
    """
    product_ids: list[str]
    """적용 대상 상품 아이디
    """


def _serialize_subscription_discount_applies_to_products(obj: SubscriptionDiscountAppliesToProducts) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "PRODUCTS"
    entity["productIds"] = obj.product_ids
    return entity


def _deserialize_subscription_discount_applies_to_products(obj: Any) -> SubscriptionDiscountAppliesToProducts:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "PRODUCTS":
        raise ValueError("Expected 'PRODUCTS' for type")
    if "productIds" not in obj:
        raise KeyError("Missing required field 'productIds'")
    product_ids = obj["productIds"]
    if not isinstance(product_ids, list):
        raise ValueError("Expected list for product_ids")
    for i, item in enumerate(product_ids):
        if not isinstance(item, str):
            raise ValueError("Expected str for item")
    return SubscriptionDiscountAppliesToProducts(product_ids)

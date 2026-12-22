from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionDiscountProductsNotInSubscriptionError:
    """구독 할인의 적용 대상 상품이 구독에 담겨 있지 않은 경우
    """
    product_ids: list[str]
    """구독에 담겨 있지 않은 상품 아이디
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_discount_products_not_in_subscription_error(obj: SubscriptionDiscountProductsNotInSubscriptionError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_DISCOUNT_PRODUCTS_NOT_IN_SUBSCRIPTION"
    entity["productIds"] = obj.product_ids
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_discount_products_not_in_subscription_error(obj: Any) -> SubscriptionDiscountProductsNotInSubscriptionError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_DISCOUNT_PRODUCTS_NOT_IN_SUBSCRIPTION":
        raise ValueError("Expected 'SUBSCRIPTION_DISCOUNT_PRODUCTS_NOT_IN_SUBSCRIPTION' for type")
    if "productIds" not in obj:
        raise KeyError("Missing required field 'productIds'")
    product_ids = obj["productIds"]
    if not isinstance(product_ids, list):
        raise ValueError("Expected list for product_ids")
    for i, item in enumerate(product_ids):
        if not isinstance(item, str):
            raise ValueError("Expected str for item")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionDiscountProductsNotInSubscriptionError(product_ids, message)

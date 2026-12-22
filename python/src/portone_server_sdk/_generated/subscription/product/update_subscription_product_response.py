from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.product.subscription_product import SubscriptionProduct, _deserialize_subscription_product, _serialize_subscription_product

@dataclass
class UpdateSubscriptionProductResponse:
    """구독 상품 수정 성공 응답
    """
    product: SubscriptionProduct
    """수정된 구독 상품
    """


def _serialize_update_subscription_product_response(obj: UpdateSubscriptionProductResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["product"] = _serialize_subscription_product(obj.product)
    return entity


def _deserialize_update_subscription_product_response(obj: Any) -> UpdateSubscriptionProductResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "product" not in obj:
        raise KeyError("Missing required field 'product'")
    product = obj["product"]
    product = _deserialize_subscription_product(product)
    return UpdateSubscriptionProductResponse(product)

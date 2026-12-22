from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.product.subscription_product import SubscriptionProduct, _deserialize_subscription_product, _serialize_subscription_product

@dataclass
class GetSubscriptionProductResponse:
    """구독 상품 조회 성공 응답
    """
    product: SubscriptionProduct
    """조회된 구독 상품
    """


def _serialize_get_subscription_product_response(obj: GetSubscriptionProductResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["product"] = _serialize_subscription_product(obj.product)
    return entity


def _deserialize_get_subscription_product_response(obj: Any) -> GetSubscriptionProductResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "product" not in obj:
        raise KeyError("Missing required field 'product'")
    product = obj["product"]
    product = _deserialize_subscription_product(product)
    return GetSubscriptionProductResponse(product)

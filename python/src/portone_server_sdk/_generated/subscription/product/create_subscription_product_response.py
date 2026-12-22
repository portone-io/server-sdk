from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.product.subscription_product import SubscriptionProduct, _deserialize_subscription_product, _serialize_subscription_product

@dataclass
class CreateSubscriptionProductResponse:
    """구독 상품 생성 성공 응답
    """
    product: SubscriptionProduct
    """생성된 구독 상품
    """


def _serialize_create_subscription_product_response(obj: CreateSubscriptionProductResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["product"] = _serialize_subscription_product(obj.product)
    return entity


def _deserialize_create_subscription_product_response(obj: Any) -> CreateSubscriptionProductResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "product" not in obj:
        raise KeyError("Missing required field 'product'")
    product = obj["product"]
    product = _deserialize_subscription_product(product)
    return CreateSubscriptionProductResponse(product)

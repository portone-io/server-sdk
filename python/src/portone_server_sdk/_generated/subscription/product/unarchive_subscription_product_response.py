from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.product.subscription_product import SubscriptionProduct, _deserialize_subscription_product, _serialize_subscription_product

@dataclass
class UnarchiveSubscriptionProductResponse:
    """구독 상품 보관 해제 성공 응답
    """
    product: SubscriptionProduct
    """반영된 구독 상품
    """


def _serialize_unarchive_subscription_product_response(obj: UnarchiveSubscriptionProductResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["product"] = _serialize_subscription_product(obj.product)
    return entity


def _deserialize_unarchive_subscription_product_response(obj: Any) -> UnarchiveSubscriptionProductResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "product" not in obj:
        raise KeyError("Missing required field 'product'")
    product = obj["product"]
    product = _deserialize_subscription_product(product)
    return UnarchiveSubscriptionProductResponse(product)

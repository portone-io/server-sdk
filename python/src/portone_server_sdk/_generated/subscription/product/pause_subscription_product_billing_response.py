from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.product.subscription_product import SubscriptionProduct, _deserialize_subscription_product, _serialize_subscription_product

@dataclass
class PauseSubscriptionProductBillingResponse:
    """구독 상품 청구 중지 성공 응답
    """
    product: SubscriptionProduct
    """반영된 구독 상품
    """


def _serialize_pause_subscription_product_billing_response(obj: PauseSubscriptionProductBillingResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["product"] = _serialize_subscription_product(obj.product)
    return entity


def _deserialize_pause_subscription_product_billing_response(obj: Any) -> PauseSubscriptionProductBillingResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "product" not in obj:
        raise KeyError("Missing required field 'product'")
    product = obj["product"]
    product = _deserialize_subscription_product(product)
    return PauseSubscriptionProductBillingResponse(product)

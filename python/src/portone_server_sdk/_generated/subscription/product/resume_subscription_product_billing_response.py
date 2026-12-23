from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.product.subscription_product import SubscriptionProduct, _deserialize_subscription_product, _serialize_subscription_product

@dataclass
class ResumeSubscriptionProductBillingResponse:
    """구독 상품 청구 재개 성공 응답
    """
    product: SubscriptionProduct
    """반영된 구독 상품
    """


def _serialize_resume_subscription_product_billing_response(obj: ResumeSubscriptionProductBillingResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["product"] = _serialize_subscription_product(obj.product)
    return entity


def _deserialize_resume_subscription_product_billing_response(obj: Any) -> ResumeSubscriptionProductBillingResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "product" not in obj:
        raise KeyError("Missing required field 'product'")
    product = obj["product"]
    product = _deserialize_subscription_product(product)
    return ResumeSubscriptionProductBillingResponse(product)

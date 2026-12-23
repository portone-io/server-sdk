from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.product.subscription_product_pricing_type import SubscriptionProductPricingType, _deserialize_subscription_product_pricing_type, _serialize_subscription_product_pricing_type

@dataclass
class SubscriptionProductPricingTypeCount:
    """구독 상품 과금 유형별 건수
    """
    pricing_type: SubscriptionProductPricingType
    """과금 유형
    """
    count: int
    """상품 수
    (int64)
    """


def _serialize_subscription_product_pricing_type_count(obj: SubscriptionProductPricingTypeCount) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["pricingType"] = _serialize_subscription_product_pricing_type(obj.pricing_type)
    entity["count"] = obj.count
    return entity


def _deserialize_subscription_product_pricing_type_count(obj: Any) -> SubscriptionProductPricingTypeCount:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "pricingType" not in obj:
        raise KeyError("Missing required field 'pricingType'")
    pricing_type = obj["pricingType"]
    pricing_type = _deserialize_subscription_product_pricing_type(pricing_type)
    if "count" not in obj:
        raise KeyError("Missing required field 'count'")
    count = obj["count"]
    if not isinstance(count, int):
        raise ValueError("Expected int for count")
    return SubscriptionProductPricingTypeCount(pricing_type, count)

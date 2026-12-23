from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionProductPricingType = Union[Literal["RECURRING", "ONE_TIME"], str]
"""구독 상품 과금 유형
"""


def _serialize_subscription_product_pricing_type(obj: SubscriptionProductPricingType) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_product_pricing_type(obj: Any) -> SubscriptionProductPricingType:
    return obj

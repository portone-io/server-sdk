from __future__ import annotations
from typing import Any, Optional, Union
from ..common.subscription_discount_applies_to_products import SubscriptionDiscountAppliesToProducts, _deserialize_subscription_discount_applies_to_products, _serialize_subscription_discount_applies_to_products
from ..common.subscription_discount_applies_to_subscription import SubscriptionDiscountAppliesToSubscription, _deserialize_subscription_discount_applies_to_subscription, _serialize_subscription_discount_applies_to_subscription

SubscriptionDiscountAppliesTo = Union[SubscriptionDiscountAppliesToProducts, SubscriptionDiscountAppliesToSubscription, dict]


def _serialize_subscription_discount_applies_to(obj: SubscriptionDiscountAppliesTo) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, SubscriptionDiscountAppliesToProducts):
        return _serialize_subscription_discount_applies_to_products(obj)
    if isinstance(obj, SubscriptionDiscountAppliesToSubscription):
        return _serialize_subscription_discount_applies_to_subscription(obj)


def _deserialize_subscription_discount_applies_to(obj: Any) -> SubscriptionDiscountAppliesTo:
    try:
        return _deserialize_subscription_discount_applies_to_products(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_applies_to_subscription(obj)
    except Exception:
        pass
    raise ValueError("Expected SubscriptionDiscountAppliesTo")

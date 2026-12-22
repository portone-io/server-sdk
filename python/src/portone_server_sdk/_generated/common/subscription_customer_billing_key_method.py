from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionCustomerBillingKeyMethod = Union[Literal["CARD", "PAYPAL", "EASY_PAY"], str]
"""구독 고객 빌링키 결제수단
"""


def _serialize_subscription_customer_billing_key_method(obj: SubscriptionCustomerBillingKeyMethod) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_customer_billing_key_method(obj: Any) -> SubscriptionCustomerBillingKeyMethod:
    return obj

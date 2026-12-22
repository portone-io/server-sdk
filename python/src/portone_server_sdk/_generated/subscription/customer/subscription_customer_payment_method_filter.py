from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionCustomerPaymentMethodFilter = Union[Literal["CARD", "PAYPAL", "EASY_PAY", "NONE"], str]
"""구독 고객 결제수단 조건
"""


def _serialize_subscription_customer_payment_method_filter(obj: SubscriptionCustomerPaymentMethodFilter) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_customer_payment_method_filter(obj: Any) -> SubscriptionCustomerPaymentMethodFilter:
    return obj

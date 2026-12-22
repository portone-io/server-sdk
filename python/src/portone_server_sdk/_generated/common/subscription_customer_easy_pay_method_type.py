from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionCustomerEasyPayMethodType = Union[Literal["CARD", "CHARGE", "TRANSFER"], str]
"""구독 고객 간편결제 하위 수단
"""


def _serialize_subscription_customer_easy_pay_method_type(obj: SubscriptionCustomerEasyPayMethodType) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_customer_easy_pay_method_type(obj: Any) -> SubscriptionCustomerEasyPayMethodType:
    return obj

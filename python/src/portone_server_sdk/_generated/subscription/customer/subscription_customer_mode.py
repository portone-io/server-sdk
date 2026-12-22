from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionCustomerMode = Union[Literal["LIVE", "TEST"], str]
"""구독 고객 모드
"""


def _serialize_subscription_customer_mode(obj: SubscriptionCustomerMode) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_customer_mode(obj: Any) -> SubscriptionCustomerMode:
    return obj

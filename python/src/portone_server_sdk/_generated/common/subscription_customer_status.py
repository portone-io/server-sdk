from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionCustomerStatus = Union[Literal["ACTIVE", "DORMANT"], str]
"""구독 고객 상태
"""


def _serialize_subscription_customer_status(obj: SubscriptionCustomerStatus) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_customer_status(obj: Any) -> SubscriptionCustomerStatus:
    return obj

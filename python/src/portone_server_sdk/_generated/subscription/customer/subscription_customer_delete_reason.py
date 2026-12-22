from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionCustomerDeleteReason = Union[Literal["CUSTOMER_REQUEST", "LONG_INACTIVE", "PAYMENT_FAILURES", "DUPLICATE", "OTHER"], str]
"""구독 고객 삭제 사유
"""


def _serialize_subscription_customer_delete_reason(obj: SubscriptionCustomerDeleteReason) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_customer_delete_reason(obj: Any) -> SubscriptionCustomerDeleteReason:
    return obj

from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionCustomerModeFilter = Union[Literal["LIVE", "TEST", "UNDECIDED"], str]
"""구독 고객 결제 구분

처음 등록한 빌링키의 채널 유형입니다.
"""


def _serialize_subscription_customer_mode_filter(obj: SubscriptionCustomerModeFilter) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_customer_mode_filter(obj: Any) -> SubscriptionCustomerModeFilter:
    return obj

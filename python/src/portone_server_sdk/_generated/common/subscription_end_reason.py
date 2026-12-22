from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionEndReason = Union[Literal["CANCELED", "ONE_TIME_EXHAUSTED", "END_DATE_REACHED"], str]
"""구독 종료 사유
"""


def _serialize_subscription_end_reason(obj: SubscriptionEndReason) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_end_reason(obj: Any) -> SubscriptionEndReason:
    return obj

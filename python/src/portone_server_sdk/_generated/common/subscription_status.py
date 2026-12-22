from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionStatus = Union[Literal["ACTIVE", "INCOMPLETE", "PAUSED", "ENDED"], str]
"""구독 상태
"""


def _serialize_subscription_status(obj: SubscriptionStatus) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_status(obj: Any) -> SubscriptionStatus:
    return obj

from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionIntervalUnit = Union[Literal["DAY", "WEEK", "MONTH", "YEAR"], str]
"""구독 주기 단위
"""


def _serialize_subscription_interval_unit(obj: SubscriptionIntervalUnit) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_interval_unit(obj: Any) -> SubscriptionIntervalUnit:
    return obj

from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription import Subscription, _deserialize_subscription, _serialize_subscription

@dataclass
class GetSubscriptionResponse:
    """구독 조회 성공 응답
    """
    subscription: Subscription
    """조회된 구독
    """


def _serialize_get_subscription_response(obj: GetSubscriptionResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["subscription"] = _serialize_subscription(obj.subscription)
    return entity


def _deserialize_get_subscription_response(obj: Any) -> GetSubscriptionResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "subscription" not in obj:
        raise KeyError("Missing required field 'subscription'")
    subscription = obj["subscription"]
    subscription = _deserialize_subscription(subscription)
    return GetSubscriptionResponse(subscription)

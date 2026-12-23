from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription import Subscription, _deserialize_subscription, _serialize_subscription

@dataclass
class ResumeSubscriptionResponse:
    """구독 재개 성공 응답
    """
    subscription: Subscription
    """반영된 구독
    """


def _serialize_resume_subscription_response(obj: ResumeSubscriptionResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["subscription"] = _serialize_subscription(obj.subscription)
    return entity


def _deserialize_resume_subscription_response(obj: Any) -> ResumeSubscriptionResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "subscription" not in obj:
        raise KeyError("Missing required field 'subscription'")
    subscription = obj["subscription"]
    subscription = _deserialize_subscription(subscription)
    return ResumeSubscriptionResponse(subscription)

from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_discount_applies_to import SubscriptionDiscountAppliesTo, _deserialize_subscription_discount_applies_to, _serialize_subscription_discount_applies_to

@dataclass
class RemoveSubscriptionDiscountBody:
    """구독 할인 제거 입력 정보
    """
    applies_to: Optional[SubscriptionDiscountAppliesTo] = field(default=None)
    """제거할 적용 범위

    미입력 시 그 할인이 붙은 모든 범위를 제거합니다.
    """


def _serialize_remove_subscription_discount_body(obj: RemoveSubscriptionDiscountBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.applies_to is not None:
        entity["appliesTo"] = _serialize_subscription_discount_applies_to(obj.applies_to)
    return entity


def _deserialize_remove_subscription_discount_body(obj: Any) -> RemoveSubscriptionDiscountBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "appliesTo" in obj:
        applies_to = obj["appliesTo"]
        applies_to = _deserialize_subscription_discount_applies_to(applies_to)
    else:
        applies_to = None
    return RemoveSubscriptionDiscountBody(applies_to)

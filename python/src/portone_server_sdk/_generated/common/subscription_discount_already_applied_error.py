from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionDiscountAlreadyAppliedError:
    """같은 구독 할인이 이미 붙어 있는 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_discount_already_applied_error(obj: SubscriptionDiscountAlreadyAppliedError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_DISCOUNT_ALREADY_APPLIED"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_discount_already_applied_error(obj: Any) -> SubscriptionDiscountAlreadyAppliedError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_DISCOUNT_ALREADY_APPLIED":
        raise ValueError("Expected 'SUBSCRIPTION_DISCOUNT_ALREADY_APPLIED' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionDiscountAlreadyAppliedError(message)

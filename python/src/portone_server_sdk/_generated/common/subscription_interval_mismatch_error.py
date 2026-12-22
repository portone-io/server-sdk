from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionIntervalMismatchError:
    """담긴 정기 상품들의 청구 주기가 서로 다르거나, 시작한 구독의 청구 주기와 다른 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_interval_mismatch_error(obj: SubscriptionIntervalMismatchError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_INTERVAL_MISMATCH"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_interval_mismatch_error(obj: Any) -> SubscriptionIntervalMismatchError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_INTERVAL_MISMATCH":
        raise ValueError("Expected 'SUBSCRIPTION_INTERVAL_MISMATCH' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionIntervalMismatchError(message)

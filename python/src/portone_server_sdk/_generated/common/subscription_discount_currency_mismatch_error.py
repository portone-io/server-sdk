from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionDiscountCurrencyMismatchError:
    """구독 할인의 통화가 구독의 통화와 다른 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_discount_currency_mismatch_error(obj: SubscriptionDiscountCurrencyMismatchError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_DISCOUNT_CURRENCY_MISMATCH"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_discount_currency_mismatch_error(obj: Any) -> SubscriptionDiscountCurrencyMismatchError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_DISCOUNT_CURRENCY_MISMATCH":
        raise ValueError("Expected 'SUBSCRIPTION_DISCOUNT_CURRENCY_MISMATCH' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionDiscountCurrencyMismatchError(message)

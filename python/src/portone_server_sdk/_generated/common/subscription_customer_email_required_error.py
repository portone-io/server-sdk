from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerEmailRequiredError:
    """인보이스 메일을 보내려는데 구독 고객의 이메일이 없는 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_customer_email_required_error(obj: SubscriptionCustomerEmailRequiredError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_CUSTOMER_EMAIL_REQUIRED"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_customer_email_required_error(obj: Any) -> SubscriptionCustomerEmailRequiredError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_CUSTOMER_EMAIL_REQUIRED":
        raise ValueError("Expected 'SUBSCRIPTION_CUSTOMER_EMAIL_REQUIRED' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionCustomerEmailRequiredError(message)

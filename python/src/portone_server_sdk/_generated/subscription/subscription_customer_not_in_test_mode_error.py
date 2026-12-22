from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerNotInTestModeError:
    """구독 고객이 테스트 고객이 아닌 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_customer_not_in_test_mode_error(obj: SubscriptionCustomerNotInTestModeError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_CUSTOMER_NOT_IN_TEST_MODE"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_customer_not_in_test_mode_error(obj: Any) -> SubscriptionCustomerNotInTestModeError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_CUSTOMER_NOT_IN_TEST_MODE":
        raise ValueError("Expected 'SUBSCRIPTION_CUSTOMER_NOT_IN_TEST_MODE' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionCustomerNotInTestModeError(message)

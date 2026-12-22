from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.customer.subscription_customer_mode import SubscriptionCustomerMode, _deserialize_subscription_customer_mode, _serialize_subscription_customer_mode

@dataclass
class SubscriptionBillingKeyModeMismatchError:
    """구독 고객 모드와 다른 모드의 빌링키인 경우
    """
    customer_mode: SubscriptionCustomerMode
    """구독 고객 모드
    """
    billing_key_mode: SubscriptionCustomerMode
    """빌링키 모드
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_billing_key_mode_mismatch_error(obj: SubscriptionBillingKeyModeMismatchError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_BILLING_KEY_MODE_MISMATCH"
    entity["customerMode"] = _serialize_subscription_customer_mode(obj.customer_mode)
    entity["billingKeyMode"] = _serialize_subscription_customer_mode(obj.billing_key_mode)
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_billing_key_mode_mismatch_error(obj: Any) -> SubscriptionBillingKeyModeMismatchError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_BILLING_KEY_MODE_MISMATCH":
        raise ValueError("Expected 'SUBSCRIPTION_BILLING_KEY_MODE_MISMATCH' for type")
    if "customerMode" not in obj:
        raise KeyError("Missing required field 'customerMode'")
    customer_mode = obj["customerMode"]
    customer_mode = _deserialize_subscription_customer_mode(customer_mode)
    if "billingKeyMode" not in obj:
        raise KeyError("Missing required field 'billingKeyMode'")
    billing_key_mode = obj["billingKeyMode"]
    billing_key_mode = _deserialize_subscription_customer_mode(billing_key_mode)
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionBillingKeyModeMismatchError(customer_mode, billing_key_mode, message)

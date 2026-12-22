from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionBillingKeyRevokeFailedError:
    """빌링키 해지가 실패한 경우
    """
    message: Optional[str] = field(default=None)
    pg_code: Optional[str] = field(default=None)
    """결제사 오류 코드
    """
    pg_message: Optional[str] = field(default=None)
    """결제사 오류 메시지
    """


def _serialize_subscription_billing_key_revoke_failed_error(obj: SubscriptionBillingKeyRevokeFailedError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED"
    if obj.message is not None:
        entity["message"] = obj.message
    if obj.pg_code is not None:
        entity["pgCode"] = obj.pg_code
    if obj.pg_message is not None:
        entity["pgMessage"] = obj.pg_message
    return entity


def _deserialize_subscription_billing_key_revoke_failed_error(obj: Any) -> SubscriptionBillingKeyRevokeFailedError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED":
        raise ValueError("Expected 'SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    if "pgCode" in obj:
        pg_code = obj["pgCode"]
        if not isinstance(pg_code, str):
            raise ValueError("Expected str for pg_code")
    else:
        pg_code = None
    if "pgMessage" in obj:
        pg_message = obj["pgMessage"]
        if not isinstance(pg_message, str):
            raise ValueError("Expected str for pg_message")
    else:
        pg_message = None
    return SubscriptionBillingKeyRevokeFailedError(message, pg_code, pg_message)

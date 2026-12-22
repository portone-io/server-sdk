from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_invoice_payment_failure_reason import SubscriptionInvoicePaymentFailureReason, _deserialize_subscription_invoice_payment_failure_reason, _serialize_subscription_invoice_payment_failure_reason
from ..common.subscription_invoice_payment_failure_type import SubscriptionInvoicePaymentFailureType, _deserialize_subscription_invoice_payment_failure_type, _serialize_subscription_invoice_payment_failure_type

@dataclass
class SubscriptionInvoicePaymentFailure:
    """구독 인보이스 결제 실패 정보
    """
    type: SubscriptionInvoicePaymentFailureType
    """실패 유형
    """
    pg_code: Optional[str] = field(default=None)
    """결제사 오류 코드

    결제사가 거절한 경우에만 존재합니다.
    """
    pg_message: Optional[str] = field(default=None)
    """결제사 오류 메시지

    결제사가 거절한 경우에만 존재합니다.
    """
    message: Optional[str] = field(default=None)
    """실패 사유

    결제 요청이 검증에서 거절되는 등 사유 문장이 있는 경우에만 존재합니다.
    """
    reason: Optional[SubscriptionInvoicePaymentFailureReason] = field(default=None)
    """실패 사유 분류

    결제사가 거절한 경우에만 존재합니다.
    """


def _serialize_subscription_invoice_payment_failure(obj: SubscriptionInvoicePaymentFailure) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = _serialize_subscription_invoice_payment_failure_type(obj.type)
    if obj.pg_code is not None:
        entity["pgCode"] = obj.pg_code
    if obj.pg_message is not None:
        entity["pgMessage"] = obj.pg_message
    if obj.message is not None:
        entity["message"] = obj.message
    if obj.reason is not None:
        entity["reason"] = _serialize_subscription_invoice_payment_failure_reason(obj.reason)
    return entity


def _deserialize_subscription_invoice_payment_failure(obj: Any) -> SubscriptionInvoicePaymentFailure:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    type = _deserialize_subscription_invoice_payment_failure_type(type)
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
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    if "reason" in obj:
        reason = obj["reason"]
        reason = _deserialize_subscription_invoice_payment_failure_reason(reason)
    else:
        reason = None
    return SubscriptionInvoicePaymentFailure(type, pg_code, pg_message, message, reason)

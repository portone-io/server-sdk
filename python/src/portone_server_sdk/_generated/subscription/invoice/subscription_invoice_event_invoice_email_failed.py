from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_email_event_type import SubscriptionInvoiceEmailEventType, _deserialize_subscription_invoice_email_event_type, _serialize_subscription_invoice_email_event_type
from ...subscription.invoice.subscription_invoice_email_failure_reason import SubscriptionInvoiceEmailFailureReason, _deserialize_subscription_invoice_email_failure_reason, _serialize_subscription_invoice_email_failure_reason

@dataclass
class SubscriptionInvoiceEventInvoiceEmailFailed:
    """인보이스 메일 발송 실패

    여러 번 다시 시도했지만 보내지 못했습니다. 처리내역 시각은 발송을 멈춘 시각입니다.
    """
    """구독 인보이스 처리내역 내용
    """
    email_type: SubscriptionInvoiceEmailEventType
    """메일 유형
    """
    to_address: str
    """받는 이메일 주소
    """
    reason: SubscriptionInvoiceEmailFailureReason
    """실패 사유
    """


def _serialize_subscription_invoice_event_invoice_email_failed(obj: SubscriptionInvoiceEventInvoiceEmailFailed) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "INVOICE_EMAIL_FAILED"
    entity["emailType"] = _serialize_subscription_invoice_email_event_type(obj.email_type)
    entity["toAddress"] = obj.to_address
    entity["reason"] = _serialize_subscription_invoice_email_failure_reason(obj.reason)
    return entity


def _deserialize_subscription_invoice_event_invoice_email_failed(obj: Any) -> SubscriptionInvoiceEventInvoiceEmailFailed:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "INVOICE_EMAIL_FAILED":
        raise ValueError("Expected 'INVOICE_EMAIL_FAILED' for type")
    if "emailType" not in obj:
        raise KeyError("Missing required field 'emailType'")
    email_type = obj["emailType"]
    email_type = _deserialize_subscription_invoice_email_event_type(email_type)
    if "toAddress" not in obj:
        raise KeyError("Missing required field 'toAddress'")
    to_address = obj["toAddress"]
    if not isinstance(to_address, str):
        raise ValueError("Expected str for to_address")
    if "reason" not in obj:
        raise KeyError("Missing required field 'reason'")
    reason = obj["reason"]
    reason = _deserialize_subscription_invoice_email_failure_reason(reason)
    return SubscriptionInvoiceEventInvoiceEmailFailed(email_type, to_address, reason)

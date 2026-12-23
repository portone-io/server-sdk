from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_email_event_type import SubscriptionInvoiceEmailEventType, _deserialize_subscription_invoice_email_event_type, _serialize_subscription_invoice_email_event_type

@dataclass
class SubscriptionInvoiceEventInvoiceEmailSent:
    """인보이스 메일 발송

    처리내역 시각은 보낸 시각입니다.
    """
    """구독 인보이스 처리내역 내용
    """
    email_type: SubscriptionInvoiceEmailEventType
    """메일 유형
    """
    to_address: str
    """받는 이메일 주소

    보낸 뒤 고객 정보가 바뀌어도 보낸 때의 주소입니다.
    """


def _serialize_subscription_invoice_event_invoice_email_sent(obj: SubscriptionInvoiceEventInvoiceEmailSent) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "INVOICE_EMAIL_SENT"
    entity["emailType"] = _serialize_subscription_invoice_email_event_type(obj.email_type)
    entity["toAddress"] = obj.to_address
    return entity


def _deserialize_subscription_invoice_event_invoice_email_sent(obj: Any) -> SubscriptionInvoiceEventInvoiceEmailSent:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "INVOICE_EMAIL_SENT":
        raise ValueError("Expected 'INVOICE_EMAIL_SENT' for type")
    if "emailType" not in obj:
        raise KeyError("Missing required field 'emailType'")
    email_type = obj["emailType"]
    email_type = _deserialize_subscription_invoice_email_event_type(email_type)
    if "toAddress" not in obj:
        raise KeyError("Missing required field 'toAddress'")
    to_address = obj["toAddress"]
    if not isinstance(to_address, str):
        raise ValueError("Expected str for to_address")
    return SubscriptionInvoiceEventInvoiceEmailSent(email_type, to_address)

from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceEmailSenderDomainNotVerifiedError:
    """인증된 발신 도메인이 없어 우리 회사 이메일로 보내는 인보이스 메일 템플릿을 활성 상태로 둘 수 없는 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_invoice_email_sender_domain_not_verified_error(obj: SubscriptionInvoiceEmailSenderDomainNotVerifiedError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_INVOICE_EMAIL_SENDER_DOMAIN_NOT_VERIFIED"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_invoice_email_sender_domain_not_verified_error(obj: Any) -> SubscriptionInvoiceEmailSenderDomainNotVerifiedError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_INVOICE_EMAIL_SENDER_DOMAIN_NOT_VERIFIED":
        raise ValueError("Expected 'SUBSCRIPTION_INVOICE_EMAIL_SENDER_DOMAIN_NOT_VERIFIED' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionInvoiceEmailSenderDomainNotVerifiedError(message)

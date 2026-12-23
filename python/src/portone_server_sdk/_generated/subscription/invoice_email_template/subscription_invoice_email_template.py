from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_email_event_type import SubscriptionInvoiceEmailEventType, _deserialize_subscription_invoice_email_event_type, _serialize_subscription_invoice_email_event_type
from ...subscription.invoice_email_template.subscription_invoice_email_from_email import SubscriptionInvoiceEmailFromEmail, _deserialize_subscription_invoice_email_from_email, _serialize_subscription_invoice_email_from_email
from ...subscription.invoice_email_template.subscription_invoice_email_senders import SubscriptionInvoiceEmailSenders, _deserialize_subscription_invoice_email_senders, _serialize_subscription_invoice_email_senders

@dataclass
class SubscriptionInvoiceEmailTemplate:
    """인보이스 메일 템플릿

    상점에 여러 개 둘 수 있고 활성 템플릿은 상점당 하나입니다. 활성 템플릿이 없으면 인보이스 메일을 보내지 않습니다.
    """
    id: str
    """템플릿 아이디
    """
    name: str
    """템플릿 이름
    """
    senders: SubscriptionInvoiceEmailSenders
    """발신자 정보
    """
    from_email: SubscriptionInvoiceEmailFromEmail
    """발신 이메일
    """
    events: list[SubscriptionInvoiceEmailEventType]
    """보낼 메일 유형
    """
    is_active: bool
    """활성 여부
    """
    created_at: str
    """생성 시각
    (RFC 3339 date-time)
    """
    updated_at: str
    """수정 시각
    (RFC 3339 date-time)
    """
    logo_image_url: Optional[str] = field(default=None)
    """로고 이미지 주소

    메일 상단에 표시하는 로고 이미지 주소입니다.
    """


def _serialize_subscription_invoice_email_template(obj: SubscriptionInvoiceEmailTemplate) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["name"] = obj.name
    entity["senders"] = _serialize_subscription_invoice_email_senders(obj.senders)
    entity["fromEmail"] = _serialize_subscription_invoice_email_from_email(obj.from_email)
    entity["events"] = list(map(_serialize_subscription_invoice_email_event_type, obj.events))
    entity["isActive"] = obj.is_active
    entity["createdAt"] = obj.created_at
    entity["updatedAt"] = obj.updated_at
    if obj.logo_image_url is not None:
        entity["logoImageUrl"] = obj.logo_image_url
    return entity


def _deserialize_subscription_invoice_email_template(obj: Any) -> SubscriptionInvoiceEmailTemplate:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
    if "name" not in obj:
        raise KeyError("Missing required field 'name'")
    name = obj["name"]
    if not isinstance(name, str):
        raise ValueError("Expected str for name")
    if "senders" not in obj:
        raise KeyError("Missing required field 'senders'")
    senders = obj["senders"]
    senders = _deserialize_subscription_invoice_email_senders(senders)
    if "fromEmail" not in obj:
        raise KeyError("Missing required field 'fromEmail'")
    from_email = obj["fromEmail"]
    from_email = _deserialize_subscription_invoice_email_from_email(from_email)
    if "events" not in obj:
        raise KeyError("Missing required field 'events'")
    events = obj["events"]
    if not isinstance(events, list):
        raise ValueError("Expected list for events")
    for i, item in enumerate(events):
        item = _deserialize_subscription_invoice_email_event_type(item)
        events[i] = item
    if "isActive" not in obj:
        raise KeyError("Missing required field 'isActive'")
    is_active = obj["isActive"]
    if not isinstance(is_active, bool):
        raise ValueError("Expected bool for is_active")
    if "createdAt" not in obj:
        raise KeyError("Missing required field 'createdAt'")
    created_at = obj["createdAt"]
    if not isinstance(created_at, str):
        raise ValueError("Expected str for created_at")
    if "updatedAt" not in obj:
        raise KeyError("Missing required field 'updatedAt'")
    updated_at = obj["updatedAt"]
    if not isinstance(updated_at, str):
        raise ValueError("Expected str for updated_at")
    if "logoImageUrl" in obj:
        logo_image_url = obj["logoImageUrl"]
        if not isinstance(logo_image_url, str):
            raise ValueError("Expected str for logo_image_url")
    else:
        logo_image_url = None
    return SubscriptionInvoiceEmailTemplate(id, name, senders, from_email, events, is_active, created_at, updated_at, logo_image_url)

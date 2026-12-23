from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_email_event_type import SubscriptionInvoiceEmailEventType, _deserialize_subscription_invoice_email_event_type, _serialize_subscription_invoice_email_event_type
from ...subscription.invoice_email_template.subscription_invoice_email_from_email import SubscriptionInvoiceEmailFromEmail, _deserialize_subscription_invoice_email_from_email, _serialize_subscription_invoice_email_from_email
from ...subscription.invoice_email_template.subscription_invoice_email_senders import SubscriptionInvoiceEmailSenders, _deserialize_subscription_invoice_email_senders, _serialize_subscription_invoice_email_senders

@dataclass
class CreateSubscriptionInvoiceEmailTemplateBody:
    """인보이스 메일 템플릿 생성 입력 정보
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
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    logo_image_url: Optional[str] = field(default=None)
    """로고 이미지 주소

    메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다.
    """


def _serialize_create_subscription_invoice_email_template_body(obj: CreateSubscriptionInvoiceEmailTemplateBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["name"] = obj.name
    entity["senders"] = _serialize_subscription_invoice_email_senders(obj.senders)
    entity["fromEmail"] = _serialize_subscription_invoice_email_from_email(obj.from_email)
    entity["events"] = list(map(_serialize_subscription_invoice_email_event_type, obj.events))
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.logo_image_url is not None:
        entity["logoImageUrl"] = obj.logo_image_url
    return entity


def _deserialize_create_subscription_invoice_email_template_body(obj: Any) -> CreateSubscriptionInvoiceEmailTemplateBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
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
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "logoImageUrl" in obj:
        logo_image_url = obj["logoImageUrl"]
        if not isinstance(logo_image_url, str):
            raise ValueError("Expected str for logo_image_url")
    else:
        logo_image_url = None
    return CreateSubscriptionInvoiceEmailTemplateBody(name, senders, from_email, events, store_id, logo_image_url)

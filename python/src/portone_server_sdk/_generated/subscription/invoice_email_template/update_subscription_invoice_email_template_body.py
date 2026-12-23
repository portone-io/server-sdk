from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_email_event_type import SubscriptionInvoiceEmailEventType, _deserialize_subscription_invoice_email_event_type, _serialize_subscription_invoice_email_event_type
from ...subscription.invoice_email_template.subscription_invoice_email_from_email import SubscriptionInvoiceEmailFromEmail, _deserialize_subscription_invoice_email_from_email, _serialize_subscription_invoice_email_from_email
from ...subscription.invoice_email_template.update_subscription_invoice_email_template_body_senders import UpdateSubscriptionInvoiceEmailTemplateBodySenders, _deserialize_update_subscription_invoice_email_template_body_senders, _serialize_update_subscription_invoice_email_template_body_senders

@dataclass
class UpdateSubscriptionInvoiceEmailTemplateBody:
    """인보이스 메일 템플릿 수정 입력 정보

    입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    name: Optional[str] = field(default=None)
    """템플릿 이름
    """
    logo_image_url: Optional[str] = field(default=None)
    """로고 이미지 주소

    메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다. null을 보내면 지웁니다.
    """
    senders: Optional[UpdateSubscriptionInvoiceEmailTemplateBodySenders] = field(default=None)
    """발신자 정보
    """
    from_email: Optional[SubscriptionInvoiceEmailFromEmail] = field(default=None)
    """발신 이메일

    입력한 값으로 교체합니다.
    """
    events: Optional[list[SubscriptionInvoiceEmailEventType]] = field(default=None)
    """보낼 메일 유형

    입력한 값으로 전체를 교체합니다.
    """


def _serialize_update_subscription_invoice_email_template_body(obj: UpdateSubscriptionInvoiceEmailTemplateBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.name is not None:
        entity["name"] = obj.name
    if obj.logo_image_url is not None:
        entity["logoImageUrl"] = obj.logo_image_url
    if obj.senders is not None:
        entity["senders"] = _serialize_update_subscription_invoice_email_template_body_senders(obj.senders)
    if obj.from_email is not None:
        entity["fromEmail"] = _serialize_subscription_invoice_email_from_email(obj.from_email)
    if obj.events is not None:
        entity["events"] = list(map(_serialize_subscription_invoice_email_event_type, obj.events))
    return entity


def _deserialize_update_subscription_invoice_email_template_body(obj: Any) -> UpdateSubscriptionInvoiceEmailTemplateBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "name" in obj:
        name = obj["name"]
        if not isinstance(name, str):
            raise ValueError("Expected str for name")
    else:
        name = None
    if "logoImageUrl" in obj:
        logo_image_url = obj["logoImageUrl"]
        if not isinstance(logo_image_url, str):
            raise ValueError("Expected str for logo_image_url")
    else:
        logo_image_url = None
    if "senders" in obj:
        senders = obj["senders"]
        senders = _deserialize_update_subscription_invoice_email_template_body_senders(senders)
    else:
        senders = None
    if "fromEmail" in obj:
        from_email = obj["fromEmail"]
        from_email = _deserialize_subscription_invoice_email_from_email(from_email)
    else:
        from_email = None
    if "events" in obj:
        events = obj["events"]
        if not isinstance(events, list):
            raise ValueError("Expected list for events")
        for i, item in enumerate(events):
            item = _deserialize_subscription_invoice_email_event_type(item)
            events[i] = item
    else:
        events = None
    return UpdateSubscriptionInvoiceEmailTemplateBody(store_id, name, logo_image_url, senders, from_email, events)

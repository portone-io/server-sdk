from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.invoice_email_template.update_subscription_invoice_email_template_body_sender import UpdateSubscriptionInvoiceEmailTemplateBodySender, _deserialize_update_subscription_invoice_email_template_body_sender, _serialize_update_subscription_invoice_email_template_body_sender

@dataclass
class UpdateSubscriptionInvoiceEmailTemplateBodySenders:
    """메일 언어별 발신자 정보 수정 입력

    언어마다 입력한 필드만 고칩니다. 정보가 없던 언어는 입력한 값으로 새로 만듭니다.
    """
    ko_kr: Optional[UpdateSubscriptionInvoiceEmailTemplateBodySender] = field(default=None)
    """한국어

    null로 지울 수 없습니다. 상호(companyName)는 필수입니다.
    """
    en_us: Optional[UpdateSubscriptionInvoiceEmailTemplateBodySender] = field(default=None)
    """영어

    null을 보내면 지웁니다.
    """
    ja_jp: Optional[UpdateSubscriptionInvoiceEmailTemplateBodySender] = field(default=None)
    """일본어

    null을 보내면 지웁니다.
    """


def _serialize_update_subscription_invoice_email_template_body_senders(obj: UpdateSubscriptionInvoiceEmailTemplateBodySenders) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.ko_kr is not None:
        entity["koKr"] = _serialize_update_subscription_invoice_email_template_body_sender(obj.ko_kr)
    if obj.en_us is not None:
        entity["enUs"] = _serialize_update_subscription_invoice_email_template_body_sender(obj.en_us)
    if obj.ja_jp is not None:
        entity["jaJp"] = _serialize_update_subscription_invoice_email_template_body_sender(obj.ja_jp)
    return entity


def _deserialize_update_subscription_invoice_email_template_body_senders(obj: Any) -> UpdateSubscriptionInvoiceEmailTemplateBodySenders:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "koKr" in obj:
        ko_kr = obj["koKr"]
        ko_kr = _deserialize_update_subscription_invoice_email_template_body_sender(ko_kr)
    else:
        ko_kr = None
    if "enUs" in obj:
        en_us = obj["enUs"]
        en_us = _deserialize_update_subscription_invoice_email_template_body_sender(en_us)
    else:
        en_us = None
    if "jaJp" in obj:
        ja_jp = obj["jaJp"]
        ja_jp = _deserialize_update_subscription_invoice_email_template_body_sender(ja_jp)
    else:
        ja_jp = None
    return UpdateSubscriptionInvoiceEmailTemplateBodySenders(ko_kr, en_us, ja_jp)

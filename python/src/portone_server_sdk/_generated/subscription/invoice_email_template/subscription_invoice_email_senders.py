from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.invoice_email_template.subscription_invoice_email_sender import SubscriptionInvoiceEmailSender, _deserialize_subscription_invoice_email_sender, _serialize_subscription_invoice_email_sender

@dataclass
class SubscriptionInvoiceEmailSenders:
    """메일 언어별 발신자 정보

    영어·일본어 정보가 없거나 필드가 비어 있으면 한국어 값을 씁니다.
    """
    ko_kr: SubscriptionInvoiceEmailSender
    """한국어

    상호(companyName)는 필수입니다. 나머지 필드는 선택입니다.
    """
    en_us: Optional[SubscriptionInvoiceEmailSender] = field(default=None)
    """영어
    """
    ja_jp: Optional[SubscriptionInvoiceEmailSender] = field(default=None)
    """일본어
    """


def _serialize_subscription_invoice_email_senders(obj: SubscriptionInvoiceEmailSenders) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["koKr"] = _serialize_subscription_invoice_email_sender(obj.ko_kr)
    if obj.en_us is not None:
        entity["enUs"] = _serialize_subscription_invoice_email_sender(obj.en_us)
    if obj.ja_jp is not None:
        entity["jaJp"] = _serialize_subscription_invoice_email_sender(obj.ja_jp)
    return entity


def _deserialize_subscription_invoice_email_senders(obj: Any) -> SubscriptionInvoiceEmailSenders:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "koKr" not in obj:
        raise KeyError("Missing required field 'koKr'")
    ko_kr = obj["koKr"]
    ko_kr = _deserialize_subscription_invoice_email_sender(ko_kr)
    if "enUs" in obj:
        en_us = obj["enUs"]
        en_us = _deserialize_subscription_invoice_email_sender(en_us)
    else:
        en_us = None
    if "jaJp" in obj:
        ja_jp = obj["jaJp"]
        ja_jp = _deserialize_subscription_invoice_email_sender(ja_jp)
    else:
        ja_jp = None
    return SubscriptionInvoiceEmailSenders(ko_kr, en_us, ja_jp)

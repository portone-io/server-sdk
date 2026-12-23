from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceEmailFromEmailPortone:
    """포트원 이메일

    포트원 주소(no-reply@portone.io)로 보냅니다.
    """
    pass
    """인보이스 메일 발신 이메일
    """


def _serialize_subscription_invoice_email_from_email_portone(obj: SubscriptionInvoiceEmailFromEmailPortone) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "PORTONE"
    return entity


def _deserialize_subscription_invoice_email_from_email_portone(obj: Any) -> SubscriptionInvoiceEmailFromEmailPortone:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "PORTONE":
        raise ValueError("Expected 'PORTONE' for type")
    return SubscriptionInvoiceEmailFromEmailPortone()

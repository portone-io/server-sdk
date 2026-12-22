from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceEmailTemplateActiveError:
    """활성 인보이스 메일 템플릿이라 삭제할 수 없는 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_invoice_email_template_active_error(obj: SubscriptionInvoiceEmailTemplateActiveError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_ACTIVE"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_invoice_email_template_active_error(obj: Any) -> SubscriptionInvoiceEmailTemplateActiveError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_ACTIVE":
        raise ValueError("Expected 'SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_ACTIVE' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionInvoiceEmailTemplateActiveError(message)

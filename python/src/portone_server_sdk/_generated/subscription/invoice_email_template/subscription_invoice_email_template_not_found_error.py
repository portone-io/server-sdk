from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceEmailTemplateNotFoundError:
    """요청된 인보이스 메일 템플릿이 존재하지 않는 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_invoice_email_template_not_found_error(obj: SubscriptionInvoiceEmailTemplateNotFoundError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NOT_FOUND"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_invoice_email_template_not_found_error(obj: Any) -> SubscriptionInvoiceEmailTemplateNotFoundError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NOT_FOUND":
        raise ValueError("Expected 'SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NOT_FOUND' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionInvoiceEmailTemplateNotFoundError(message)

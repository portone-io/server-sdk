from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceEmailTemplateNameAlreadyExistsError:
    """상점에 같은 이름의 인보이스 메일 템플릿이 이미 있는 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_invoice_email_template_name_already_exists_error(obj: SubscriptionInvoiceEmailTemplateNameAlreadyExistsError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NAME_ALREADY_EXISTS"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_invoice_email_template_name_already_exists_error(obj: Any) -> SubscriptionInvoiceEmailTemplateNameAlreadyExistsError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NAME_ALREADY_EXISTS":
        raise ValueError("Expected 'SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NAME_ALREADY_EXISTS' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionInvoiceEmailTemplateNameAlreadyExistsError(message)

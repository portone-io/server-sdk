from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.invoice_email_template.subscription_invoice_email_template import SubscriptionInvoiceEmailTemplate, _deserialize_subscription_invoice_email_template, _serialize_subscription_invoice_email_template

@dataclass
class ActivateSubscriptionInvoiceEmailTemplateResponse:
    """인보이스 메일 템플릿 활성화 성공 응답
    """
    invoice_email_template: SubscriptionInvoiceEmailTemplate
    """반영된 인보이스 메일 템플릿
    """


def _serialize_activate_subscription_invoice_email_template_response(obj: ActivateSubscriptionInvoiceEmailTemplateResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["invoiceEmailTemplate"] = _serialize_subscription_invoice_email_template(obj.invoice_email_template)
    return entity


def _deserialize_activate_subscription_invoice_email_template_response(obj: Any) -> ActivateSubscriptionInvoiceEmailTemplateResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "invoiceEmailTemplate" not in obj:
        raise KeyError("Missing required field 'invoiceEmailTemplate'")
    invoice_email_template = obj["invoiceEmailTemplate"]
    invoice_email_template = _deserialize_subscription_invoice_email_template(invoice_email_template)
    return ActivateSubscriptionInvoiceEmailTemplateResponse(invoice_email_template)

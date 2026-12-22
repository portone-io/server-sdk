from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class DeleteSubscriptionInvoiceEmailTemplateResponse:
    """인보이스 메일 템플릿 삭제 성공 응답
    """
    invoice_email_template_id: str
    """삭제된 인보이스 메일 템플릿 아이디
    """


def _serialize_delete_subscription_invoice_email_template_response(obj: DeleteSubscriptionInvoiceEmailTemplateResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["invoiceEmailTemplateId"] = obj.invoice_email_template_id
    return entity


def _deserialize_delete_subscription_invoice_email_template_response(obj: Any) -> DeleteSubscriptionInvoiceEmailTemplateResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "invoiceEmailTemplateId" not in obj:
        raise KeyError("Missing required field 'invoiceEmailTemplateId'")
    invoice_email_template_id = obj["invoiceEmailTemplateId"]
    if not isinstance(invoice_email_template_id, str):
        raise ValueError("Expected str for invoice_email_template_id")
    return DeleteSubscriptionInvoiceEmailTemplateResponse(invoice_email_template_id)

from __future__ import annotations
from typing import Any, Optional, Union
from ...subscription.invoice_email_template.subscription_invoice_email_from_email_company import SubscriptionInvoiceEmailFromEmailCompany, _deserialize_subscription_invoice_email_from_email_company, _serialize_subscription_invoice_email_from_email_company
from ...subscription.invoice_email_template.subscription_invoice_email_from_email_portone import SubscriptionInvoiceEmailFromEmailPortone, _deserialize_subscription_invoice_email_from_email_portone, _serialize_subscription_invoice_email_from_email_portone

SubscriptionInvoiceEmailFromEmail = Union[SubscriptionInvoiceEmailFromEmailCompany, SubscriptionInvoiceEmailFromEmailPortone, dict]


def _serialize_subscription_invoice_email_from_email(obj: SubscriptionInvoiceEmailFromEmail) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, SubscriptionInvoiceEmailFromEmailCompany):
        return _serialize_subscription_invoice_email_from_email_company(obj)
    if isinstance(obj, SubscriptionInvoiceEmailFromEmailPortone):
        return _serialize_subscription_invoice_email_from_email_portone(obj)


def _deserialize_subscription_invoice_email_from_email(obj: Any) -> SubscriptionInvoiceEmailFromEmail:
    try:
        return _deserialize_subscription_invoice_email_from_email_company(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_email_from_email_portone(obj)
    except Exception:
        pass
    raise ValueError("Expected SubscriptionInvoiceEmailFromEmail")

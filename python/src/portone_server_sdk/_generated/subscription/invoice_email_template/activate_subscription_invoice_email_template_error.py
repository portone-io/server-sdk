from __future__ import annotations
from typing import Any, Optional, Union
from ...common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ...common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ...subscription.invoice_email_template.subscription_invoice_email_sender_domain_not_verified_error import SubscriptionInvoiceEmailSenderDomainNotVerifiedError, _deserialize_subscription_invoice_email_sender_domain_not_verified_error, _serialize_subscription_invoice_email_sender_domain_not_verified_error
from ...subscription.invoice_email_template.subscription_invoice_email_template_not_found_error import SubscriptionInvoiceEmailTemplateNotFoundError, _deserialize_subscription_invoice_email_template_not_found_error, _serialize_subscription_invoice_email_template_not_found_error
from ...common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

ActivateSubscriptionInvoiceEmailTemplateError = Union[ForbiddenError, InvalidRequestError, SubscriptionInvoiceEmailSenderDomainNotVerifiedError, SubscriptionInvoiceEmailTemplateNotFoundError, UnauthorizedError, dict]


def _serialize_activate_subscription_invoice_email_template_error(obj: ActivateSubscriptionInvoiceEmailTemplateError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionInvoiceEmailSenderDomainNotVerifiedError):
        return _serialize_subscription_invoice_email_sender_domain_not_verified_error(obj)
    if isinstance(obj, SubscriptionInvoiceEmailTemplateNotFoundError):
        return _serialize_subscription_invoice_email_template_not_found_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_activate_subscription_invoice_email_template_error(obj: Any) -> ActivateSubscriptionInvoiceEmailTemplateError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_email_sender_domain_not_verified_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_email_template_not_found_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_unauthorized_error(obj)
    except Exception:
        pass
    raise ValueError("Expected ActivateSubscriptionInvoiceEmailTemplateError")

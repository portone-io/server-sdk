from __future__ import annotations
from typing import Any, Optional, Union
from ...common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ...common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ...common.subscription_customer_has_no_billing_key_error import SubscriptionCustomerHasNoBillingKeyError, _deserialize_subscription_customer_has_no_billing_key_error, _serialize_subscription_customer_has_no_billing_key_error
from ...subscription.invoice.subscription_invoice_already_regenerated_error import SubscriptionInvoiceAlreadyRegeneratedError, _deserialize_subscription_invoice_already_regenerated_error, _serialize_subscription_invoice_already_regenerated_error
from ...subscription.invoice.subscription_invoice_not_found_error import SubscriptionInvoiceNotFoundError, _deserialize_subscription_invoice_not_found_error, _serialize_subscription_invoice_not_found_error
from ...subscription.invoice.subscription_invoice_status_not_allowed_error import SubscriptionInvoiceStatusNotAllowedError, _deserialize_subscription_invoice_status_not_allowed_error, _serialize_subscription_invoice_status_not_allowed_error
from ...common.subscription_status_not_allowed_error import SubscriptionStatusNotAllowedError, _deserialize_subscription_status_not_allowed_error, _serialize_subscription_status_not_allowed_error
from ...common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

RegenerateSubscriptionInvoiceError = Union[ForbiddenError, InvalidRequestError, SubscriptionCustomerHasNoBillingKeyError, SubscriptionInvoiceAlreadyRegeneratedError, SubscriptionInvoiceNotFoundError, SubscriptionInvoiceStatusNotAllowedError, SubscriptionStatusNotAllowedError, UnauthorizedError, dict]


def _serialize_regenerate_subscription_invoice_error(obj: RegenerateSubscriptionInvoiceError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionCustomerHasNoBillingKeyError):
        return _serialize_subscription_customer_has_no_billing_key_error(obj)
    if isinstance(obj, SubscriptionInvoiceAlreadyRegeneratedError):
        return _serialize_subscription_invoice_already_regenerated_error(obj)
    if isinstance(obj, SubscriptionInvoiceNotFoundError):
        return _serialize_subscription_invoice_not_found_error(obj)
    if isinstance(obj, SubscriptionInvoiceStatusNotAllowedError):
        return _serialize_subscription_invoice_status_not_allowed_error(obj)
    if isinstance(obj, SubscriptionStatusNotAllowedError):
        return _serialize_subscription_status_not_allowed_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_regenerate_subscription_invoice_error(obj: Any) -> RegenerateSubscriptionInvoiceError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_has_no_billing_key_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_already_regenerated_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_not_found_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_status_not_allowed_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_status_not_allowed_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_unauthorized_error(obj)
    except Exception:
        pass
    raise ValueError("Expected RegenerateSubscriptionInvoiceError")

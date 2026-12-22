from __future__ import annotations
from typing import Any, Optional, Union
from ...common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ...common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ...subscription.invoice.subscription_invoice_not_found_error import SubscriptionInvoiceNotFoundError, _deserialize_subscription_invoice_not_found_error, _serialize_subscription_invoice_not_found_error
from ...subscription.invoice.subscription_invoice_status_not_allowed_error import SubscriptionInvoiceStatusNotAllowedError, _deserialize_subscription_invoice_status_not_allowed_error, _serialize_subscription_invoice_status_not_allowed_error
from ...common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

SettleSubscriptionInvoiceError = Union[ForbiddenError, InvalidRequestError, SubscriptionInvoiceNotFoundError, SubscriptionInvoiceStatusNotAllowedError, UnauthorizedError, dict]


def _serialize_settle_subscription_invoice_error(obj: SettleSubscriptionInvoiceError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionInvoiceNotFoundError):
        return _serialize_subscription_invoice_not_found_error(obj)
    if isinstance(obj, SubscriptionInvoiceStatusNotAllowedError):
        return _serialize_subscription_invoice_status_not_allowed_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_settle_subscription_invoice_error(obj: Any) -> SettleSubscriptionInvoiceError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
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
        return _deserialize_unauthorized_error(obj)
    except Exception:
        pass
    raise ValueError("Expected SettleSubscriptionInvoiceError")

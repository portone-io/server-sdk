from __future__ import annotations
from typing import Any, Optional, Union
from ..common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ..common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ..common.subscription_not_found_error import SubscriptionNotFoundError, _deserialize_subscription_not_found_error, _serialize_subscription_not_found_error
from ..common.subscription_status_not_allowed_error import SubscriptionStatusNotAllowedError, _deserialize_subscription_status_not_allowed_error, _serialize_subscription_status_not_allowed_error
from ..common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

PreviewSubscriptionInvoiceError = Union[ForbiddenError, InvalidRequestError, SubscriptionNotFoundError, SubscriptionStatusNotAllowedError, UnauthorizedError, dict]


def _serialize_preview_subscription_invoice_error(obj: PreviewSubscriptionInvoiceError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionNotFoundError):
        return _serialize_subscription_not_found_error(obj)
    if isinstance(obj, SubscriptionStatusNotAllowedError):
        return _serialize_subscription_status_not_allowed_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_preview_subscription_invoice_error(obj: Any) -> PreviewSubscriptionInvoiceError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_not_found_error(obj)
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
    raise ValueError("Expected PreviewSubscriptionInvoiceError")

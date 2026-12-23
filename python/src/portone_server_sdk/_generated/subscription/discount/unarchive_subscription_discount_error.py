from __future__ import annotations
from typing import Any, Optional, Union
from ...common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ...common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ...common.subscription_discount_not_found_error import SubscriptionDiscountNotFoundError, _deserialize_subscription_discount_not_found_error, _serialize_subscription_discount_not_found_error
from ...common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

UnarchiveSubscriptionDiscountError = Union[ForbiddenError, InvalidRequestError, SubscriptionDiscountNotFoundError, UnauthorizedError, dict]


def _serialize_unarchive_subscription_discount_error(obj: UnarchiveSubscriptionDiscountError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionDiscountNotFoundError):
        return _serialize_subscription_discount_not_found_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_unarchive_subscription_discount_error(obj: Any) -> UnarchiveSubscriptionDiscountError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_not_found_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_unauthorized_error(obj)
    except Exception:
        pass
    raise ValueError("Expected UnarchiveSubscriptionDiscountError")

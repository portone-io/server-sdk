from __future__ import annotations
from typing import Any, Optional, Union
from ...common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ...common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ...subscription.discount.subscription_discount_already_exists_error import SubscriptionDiscountAlreadyExistsError, _deserialize_subscription_discount_already_exists_error, _serialize_subscription_discount_already_exists_error
from ...common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

CreateSubscriptionDiscountError = Union[ForbiddenError, InvalidRequestError, SubscriptionDiscountAlreadyExistsError, UnauthorizedError, dict]


def _serialize_create_subscription_discount_error(obj: CreateSubscriptionDiscountError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionDiscountAlreadyExistsError):
        return _serialize_subscription_discount_already_exists_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_create_subscription_discount_error(obj: Any) -> CreateSubscriptionDiscountError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_already_exists_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_unauthorized_error(obj)
    except Exception:
        pass
    raise ValueError("Expected CreateSubscriptionDiscountError")

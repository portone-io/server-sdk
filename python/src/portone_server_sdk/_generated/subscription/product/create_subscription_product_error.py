from __future__ import annotations
from typing import Any, Optional, Union
from ...common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ...common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ...subscription.product.subscription_product_already_exists_error import SubscriptionProductAlreadyExistsError, _deserialize_subscription_product_already_exists_error, _serialize_subscription_product_already_exists_error
from ...common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

CreateSubscriptionProductError = Union[ForbiddenError, InvalidRequestError, SubscriptionProductAlreadyExistsError, UnauthorizedError, dict]


def _serialize_create_subscription_product_error(obj: CreateSubscriptionProductError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionProductAlreadyExistsError):
        return _serialize_subscription_product_already_exists_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_create_subscription_product_error(obj: Any) -> CreateSubscriptionProductError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_product_already_exists_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_unauthorized_error(obj)
    except Exception:
        pass
    raise ValueError("Expected CreateSubscriptionProductError")

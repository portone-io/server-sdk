from __future__ import annotations
from typing import Any, Optional, Union
from ...common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ...common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ...common.subscription_product_not_found_error import SubscriptionProductNotFoundError, _deserialize_subscription_product_not_found_error, _serialize_subscription_product_not_found_error
from ...common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

UnarchiveSubscriptionProductError = Union[ForbiddenError, InvalidRequestError, SubscriptionProductNotFoundError, UnauthorizedError, dict]


def _serialize_unarchive_subscription_product_error(obj: UnarchiveSubscriptionProductError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionProductNotFoundError):
        return _serialize_subscription_product_not_found_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_unarchive_subscription_product_error(obj: Any) -> UnarchiveSubscriptionProductError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_product_not_found_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_unauthorized_error(obj)
    except Exception:
        pass
    raise ValueError("Expected UnarchiveSubscriptionProductError")

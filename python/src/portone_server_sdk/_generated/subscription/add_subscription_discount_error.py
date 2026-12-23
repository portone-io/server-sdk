from __future__ import annotations
from typing import Any, Optional, Union
from ..common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ..common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ..common.subscription_discount_already_applied_error import SubscriptionDiscountAlreadyAppliedError, _deserialize_subscription_discount_already_applied_error, _serialize_subscription_discount_already_applied_error
from ..common.subscription_discount_archived_error import SubscriptionDiscountArchivedError, _deserialize_subscription_discount_archived_error, _serialize_subscription_discount_archived_error
from ..common.subscription_discount_currency_mismatch_error import SubscriptionDiscountCurrencyMismatchError, _deserialize_subscription_discount_currency_mismatch_error, _serialize_subscription_discount_currency_mismatch_error
from ..common.subscription_discount_not_found_error import SubscriptionDiscountNotFoundError, _deserialize_subscription_discount_not_found_error, _serialize_subscription_discount_not_found_error
from ..common.subscription_discount_products_not_in_subscription_error import SubscriptionDiscountProductsNotInSubscriptionError, _deserialize_subscription_discount_products_not_in_subscription_error, _serialize_subscription_discount_products_not_in_subscription_error
from ..common.subscription_discount_redeem_by_passed_error import SubscriptionDiscountRedeemByPassedError, _deserialize_subscription_discount_redeem_by_passed_error, _serialize_subscription_discount_redeem_by_passed_error
from ..common.subscription_not_found_error import SubscriptionNotFoundError, _deserialize_subscription_not_found_error, _serialize_subscription_not_found_error
from ..common.subscription_status_not_allowed_error import SubscriptionStatusNotAllowedError, _deserialize_subscription_status_not_allowed_error, _serialize_subscription_status_not_allowed_error
from ..common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

AddSubscriptionDiscountError = Union[ForbiddenError, InvalidRequestError, SubscriptionDiscountAlreadyAppliedError, SubscriptionDiscountArchivedError, SubscriptionDiscountCurrencyMismatchError, SubscriptionDiscountNotFoundError, SubscriptionDiscountProductsNotInSubscriptionError, SubscriptionDiscountRedeemByPassedError, SubscriptionNotFoundError, SubscriptionStatusNotAllowedError, UnauthorizedError, dict]


def _serialize_add_subscription_discount_error(obj: AddSubscriptionDiscountError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionDiscountAlreadyAppliedError):
        return _serialize_subscription_discount_already_applied_error(obj)
    if isinstance(obj, SubscriptionDiscountArchivedError):
        return _serialize_subscription_discount_archived_error(obj)
    if isinstance(obj, SubscriptionDiscountCurrencyMismatchError):
        return _serialize_subscription_discount_currency_mismatch_error(obj)
    if isinstance(obj, SubscriptionDiscountNotFoundError):
        return _serialize_subscription_discount_not_found_error(obj)
    if isinstance(obj, SubscriptionDiscountProductsNotInSubscriptionError):
        return _serialize_subscription_discount_products_not_in_subscription_error(obj)
    if isinstance(obj, SubscriptionDiscountRedeemByPassedError):
        return _serialize_subscription_discount_redeem_by_passed_error(obj)
    if isinstance(obj, SubscriptionNotFoundError):
        return _serialize_subscription_not_found_error(obj)
    if isinstance(obj, SubscriptionStatusNotAllowedError):
        return _serialize_subscription_status_not_allowed_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_add_subscription_discount_error(obj: Any) -> AddSubscriptionDiscountError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_already_applied_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_archived_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_currency_mismatch_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_not_found_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_products_not_in_subscription_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_redeem_by_passed_error(obj)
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
    raise ValueError("Expected AddSubscriptionDiscountError")

from __future__ import annotations
from typing import Any, Optional, Union
from ..common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ..common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ..common.subscription_customer_has_no_billing_key_error import SubscriptionCustomerHasNoBillingKeyError, _deserialize_subscription_customer_has_no_billing_key_error, _serialize_subscription_customer_has_no_billing_key_error
from ..subscription.subscription_customer_not_in_test_mode_error import SubscriptionCustomerNotInTestModeError, _deserialize_subscription_customer_not_in_test_mode_error, _serialize_subscription_customer_not_in_test_mode_error
from ..common.subscription_not_found_error import SubscriptionNotFoundError, _deserialize_subscription_not_found_error, _serialize_subscription_not_found_error
from ..common.subscription_product_billing_paused_error import SubscriptionProductBillingPausedError, _deserialize_subscription_product_billing_paused_error, _serialize_subscription_product_billing_paused_error
from ..common.subscription_status_not_allowed_error import SubscriptionStatusNotAllowedError, _deserialize_subscription_status_not_allowed_error, _serialize_subscription_status_not_allowed_error
from ..common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

ChargeTestSubscriptionError = Union[ForbiddenError, InvalidRequestError, SubscriptionCustomerHasNoBillingKeyError, SubscriptionCustomerNotInTestModeError, SubscriptionNotFoundError, SubscriptionProductBillingPausedError, SubscriptionStatusNotAllowedError, UnauthorizedError, dict]


def _serialize_charge_test_subscription_error(obj: ChargeTestSubscriptionError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionCustomerHasNoBillingKeyError):
        return _serialize_subscription_customer_has_no_billing_key_error(obj)
    if isinstance(obj, SubscriptionCustomerNotInTestModeError):
        return _serialize_subscription_customer_not_in_test_mode_error(obj)
    if isinstance(obj, SubscriptionNotFoundError):
        return _serialize_subscription_not_found_error(obj)
    if isinstance(obj, SubscriptionProductBillingPausedError):
        return _serialize_subscription_product_billing_paused_error(obj)
    if isinstance(obj, SubscriptionStatusNotAllowedError):
        return _serialize_subscription_status_not_allowed_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_charge_test_subscription_error(obj: Any) -> ChargeTestSubscriptionError:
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
        return _deserialize_subscription_customer_not_in_test_mode_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_not_found_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_product_billing_paused_error(obj)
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
    raise ValueError("Expected ChargeTestSubscriptionError")

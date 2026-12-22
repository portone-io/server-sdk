from __future__ import annotations
from typing import Any, Optional, Union
from ..common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ..common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ..common.subscription_currency_mismatch_error import SubscriptionCurrencyMismatchError, _deserialize_subscription_currency_mismatch_error, _serialize_subscription_currency_mismatch_error
from ..common.subscription_customer_email_required_error import SubscriptionCustomerEmailRequiredError, _deserialize_subscription_customer_email_required_error, _serialize_subscription_customer_email_required_error
from ..common.subscription_interval_mismatch_error import SubscriptionIntervalMismatchError, _deserialize_subscription_interval_mismatch_error, _serialize_subscription_interval_mismatch_error
from ..common.subscription_not_found_error import SubscriptionNotFoundError, _deserialize_subscription_not_found_error, _serialize_subscription_not_found_error
from ..subscription.subscription_one_time_product_not_addable_error import SubscriptionOneTimeProductNotAddableError, _deserialize_subscription_one_time_product_not_addable_error, _serialize_subscription_one_time_product_not_addable_error
from ..common.subscription_product_archived_error import SubscriptionProductArchivedError, _deserialize_subscription_product_archived_error, _serialize_subscription_product_archived_error
from ..common.subscription_product_billing_paused_error import SubscriptionProductBillingPausedError, _deserialize_subscription_product_billing_paused_error, _serialize_subscription_product_billing_paused_error
from ..common.subscription_product_not_found_error import SubscriptionProductNotFoundError, _deserialize_subscription_product_not_found_error, _serialize_subscription_product_not_found_error
from ..common.subscription_status_not_allowed_error import SubscriptionStatusNotAllowedError, _deserialize_subscription_status_not_allowed_error, _serialize_subscription_status_not_allowed_error
from ..common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

UpdateSubscriptionError = Union[ForbiddenError, InvalidRequestError, SubscriptionCurrencyMismatchError, SubscriptionCustomerEmailRequiredError, SubscriptionIntervalMismatchError, SubscriptionNotFoundError, SubscriptionOneTimeProductNotAddableError, SubscriptionProductArchivedError, SubscriptionProductBillingPausedError, SubscriptionProductNotFoundError, SubscriptionStatusNotAllowedError, UnauthorizedError, dict]


def _serialize_update_subscription_error(obj: UpdateSubscriptionError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionCurrencyMismatchError):
        return _serialize_subscription_currency_mismatch_error(obj)
    if isinstance(obj, SubscriptionCustomerEmailRequiredError):
        return _serialize_subscription_customer_email_required_error(obj)
    if isinstance(obj, SubscriptionIntervalMismatchError):
        return _serialize_subscription_interval_mismatch_error(obj)
    if isinstance(obj, SubscriptionNotFoundError):
        return _serialize_subscription_not_found_error(obj)
    if isinstance(obj, SubscriptionOneTimeProductNotAddableError):
        return _serialize_subscription_one_time_product_not_addable_error(obj)
    if isinstance(obj, SubscriptionProductArchivedError):
        return _serialize_subscription_product_archived_error(obj)
    if isinstance(obj, SubscriptionProductBillingPausedError):
        return _serialize_subscription_product_billing_paused_error(obj)
    if isinstance(obj, SubscriptionProductNotFoundError):
        return _serialize_subscription_product_not_found_error(obj)
    if isinstance(obj, SubscriptionStatusNotAllowedError):
        return _serialize_subscription_status_not_allowed_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_update_subscription_error(obj: Any) -> UpdateSubscriptionError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_currency_mismatch_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_email_required_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_interval_mismatch_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_not_found_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_one_time_product_not_addable_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_product_archived_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_product_billing_paused_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_product_not_found_error(obj)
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
    raise ValueError("Expected UpdateSubscriptionError")

from __future__ import annotations
from typing import Any, Optional, Union
from ...common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ...common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ...common.subscription_already_exists_error import SubscriptionAlreadyExistsError, _deserialize_subscription_already_exists_error, _serialize_subscription_already_exists_error
from ...subscription.customer.subscription_billing_key_already_registered_error import SubscriptionBillingKeyAlreadyRegisteredError, _deserialize_subscription_billing_key_already_registered_error, _serialize_subscription_billing_key_already_registered_error
from ...subscription.customer.subscription_billing_key_mode_mismatch_error import SubscriptionBillingKeyModeMismatchError, _deserialize_subscription_billing_key_mode_mismatch_error, _serialize_subscription_billing_key_mode_mismatch_error
from ...subscription.customer.subscription_billing_key_not_found_error import SubscriptionBillingKeyNotFoundError, _deserialize_subscription_billing_key_not_found_error, _serialize_subscription_billing_key_not_found_error
from ...common.subscription_currency_mismatch_error import SubscriptionCurrencyMismatchError, _deserialize_subscription_currency_mismatch_error, _serialize_subscription_currency_mismatch_error
from ...subscription.customer.subscription_customer_already_exists_error import SubscriptionCustomerAlreadyExistsError, _deserialize_subscription_customer_already_exists_error, _serialize_subscription_customer_already_exists_error
from ...common.subscription_customer_email_required_error import SubscriptionCustomerEmailRequiredError, _deserialize_subscription_customer_email_required_error, _serialize_subscription_customer_email_required_error
from ...common.subscription_customer_has_no_billing_key_error import SubscriptionCustomerHasNoBillingKeyError, _deserialize_subscription_customer_has_no_billing_key_error, _serialize_subscription_customer_has_no_billing_key_error
from ...common.subscription_customer_not_found_error import SubscriptionCustomerNotFoundError, _deserialize_subscription_customer_not_found_error, _serialize_subscription_customer_not_found_error
from ...common.subscription_discount_already_applied_error import SubscriptionDiscountAlreadyAppliedError, _deserialize_subscription_discount_already_applied_error, _serialize_subscription_discount_already_applied_error
from ...common.subscription_discount_archived_error import SubscriptionDiscountArchivedError, _deserialize_subscription_discount_archived_error, _serialize_subscription_discount_archived_error
from ...common.subscription_discount_currency_mismatch_error import SubscriptionDiscountCurrencyMismatchError, _deserialize_subscription_discount_currency_mismatch_error, _serialize_subscription_discount_currency_mismatch_error
from ...common.subscription_discount_not_found_error import SubscriptionDiscountNotFoundError, _deserialize_subscription_discount_not_found_error, _serialize_subscription_discount_not_found_error
from ...common.subscription_discount_products_not_in_subscription_error import SubscriptionDiscountProductsNotInSubscriptionError, _deserialize_subscription_discount_products_not_in_subscription_error, _serialize_subscription_discount_products_not_in_subscription_error
from ...common.subscription_discount_redeem_by_passed_error import SubscriptionDiscountRedeemByPassedError, _deserialize_subscription_discount_redeem_by_passed_error, _serialize_subscription_discount_redeem_by_passed_error
from ...common.subscription_interval_mismatch_error import SubscriptionIntervalMismatchError, _deserialize_subscription_interval_mismatch_error, _serialize_subscription_interval_mismatch_error
from ...common.subscription_product_archived_error import SubscriptionProductArchivedError, _deserialize_subscription_product_archived_error, _serialize_subscription_product_archived_error
from ...common.subscription_product_billing_paused_error import SubscriptionProductBillingPausedError, _deserialize_subscription_product_billing_paused_error, _serialize_subscription_product_billing_paused_error
from ...common.subscription_product_not_found_error import SubscriptionProductNotFoundError, _deserialize_subscription_product_not_found_error, _serialize_subscription_product_not_found_error
from ...common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

CreateSubscriptionCustomerError = Union[ForbiddenError, InvalidRequestError, SubscriptionAlreadyExistsError, SubscriptionBillingKeyAlreadyRegisteredError, SubscriptionBillingKeyModeMismatchError, SubscriptionBillingKeyNotFoundError, SubscriptionCurrencyMismatchError, SubscriptionCustomerAlreadyExistsError, SubscriptionCustomerEmailRequiredError, SubscriptionCustomerHasNoBillingKeyError, SubscriptionCustomerNotFoundError, SubscriptionDiscountAlreadyAppliedError, SubscriptionDiscountArchivedError, SubscriptionDiscountCurrencyMismatchError, SubscriptionDiscountNotFoundError, SubscriptionDiscountProductsNotInSubscriptionError, SubscriptionDiscountRedeemByPassedError, SubscriptionIntervalMismatchError, SubscriptionProductArchivedError, SubscriptionProductBillingPausedError, SubscriptionProductNotFoundError, UnauthorizedError, dict]


def _serialize_create_subscription_customer_error(obj: CreateSubscriptionCustomerError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionAlreadyExistsError):
        return _serialize_subscription_already_exists_error(obj)
    if isinstance(obj, SubscriptionBillingKeyAlreadyRegisteredError):
        return _serialize_subscription_billing_key_already_registered_error(obj)
    if isinstance(obj, SubscriptionBillingKeyModeMismatchError):
        return _serialize_subscription_billing_key_mode_mismatch_error(obj)
    if isinstance(obj, SubscriptionBillingKeyNotFoundError):
        return _serialize_subscription_billing_key_not_found_error(obj)
    if isinstance(obj, SubscriptionCurrencyMismatchError):
        return _serialize_subscription_currency_mismatch_error(obj)
    if isinstance(obj, SubscriptionCustomerAlreadyExistsError):
        return _serialize_subscription_customer_already_exists_error(obj)
    if isinstance(obj, SubscriptionCustomerEmailRequiredError):
        return _serialize_subscription_customer_email_required_error(obj)
    if isinstance(obj, SubscriptionCustomerHasNoBillingKeyError):
        return _serialize_subscription_customer_has_no_billing_key_error(obj)
    if isinstance(obj, SubscriptionCustomerNotFoundError):
        return _serialize_subscription_customer_not_found_error(obj)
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
    if isinstance(obj, SubscriptionIntervalMismatchError):
        return _serialize_subscription_interval_mismatch_error(obj)
    if isinstance(obj, SubscriptionProductArchivedError):
        return _serialize_subscription_product_archived_error(obj)
    if isinstance(obj, SubscriptionProductBillingPausedError):
        return _serialize_subscription_product_billing_paused_error(obj)
    if isinstance(obj, SubscriptionProductNotFoundError):
        return _serialize_subscription_product_not_found_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_create_subscription_customer_error(obj: Any) -> CreateSubscriptionCustomerError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_already_exists_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_billing_key_already_registered_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_billing_key_mode_mismatch_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_billing_key_not_found_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_currency_mismatch_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_already_exists_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_email_required_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_has_no_billing_key_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_not_found_error(obj)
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
        return _deserialize_subscription_interval_mismatch_error(obj)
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
        return _deserialize_unauthorized_error(obj)
    except Exception:
        pass
    raise ValueError("Expected CreateSubscriptionCustomerError")

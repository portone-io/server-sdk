from __future__ import annotations
from typing import Any, Optional, Union
from ...common.forbidden_error import ForbiddenError, _deserialize_forbidden_error, _serialize_forbidden_error
from ...common.invalid_request_error import InvalidRequestError, _deserialize_invalid_request_error, _serialize_invalid_request_error
from ...subscription.customer.subscription_billing_key_has_schedules_error import SubscriptionBillingKeyHasSchedulesError, _deserialize_subscription_billing_key_has_schedules_error, _serialize_subscription_billing_key_has_schedules_error
from ...subscription.customer.subscription_billing_key_revoke_failed_error import SubscriptionBillingKeyRevokeFailedError, _deserialize_subscription_billing_key_revoke_failed_error, _serialize_subscription_billing_key_revoke_failed_error
from ...common.subscription_customer_not_found_error import SubscriptionCustomerNotFoundError, _deserialize_subscription_customer_not_found_error, _serialize_subscription_customer_not_found_error
from ...common.unauthorized_error import UnauthorizedError, _deserialize_unauthorized_error, _serialize_unauthorized_error

RevokeSubscriptionCustomerPaymentMethodError = Union[ForbiddenError, InvalidRequestError, SubscriptionBillingKeyHasSchedulesError, SubscriptionBillingKeyRevokeFailedError, SubscriptionCustomerNotFoundError, UnauthorizedError, dict]


def _serialize_revoke_subscription_customer_payment_method_error(obj: RevokeSubscriptionCustomerPaymentMethodError) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, ForbiddenError):
        return _serialize_forbidden_error(obj)
    if isinstance(obj, InvalidRequestError):
        return _serialize_invalid_request_error(obj)
    if isinstance(obj, SubscriptionBillingKeyHasSchedulesError):
        return _serialize_subscription_billing_key_has_schedules_error(obj)
    if isinstance(obj, SubscriptionBillingKeyRevokeFailedError):
        return _serialize_subscription_billing_key_revoke_failed_error(obj)
    if isinstance(obj, SubscriptionCustomerNotFoundError):
        return _serialize_subscription_customer_not_found_error(obj)
    if isinstance(obj, UnauthorizedError):
        return _serialize_unauthorized_error(obj)


def _deserialize_revoke_subscription_customer_payment_method_error(obj: Any) -> RevokeSubscriptionCustomerPaymentMethodError:
    try:
        return _deserialize_forbidden_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_invalid_request_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_billing_key_has_schedules_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_billing_key_revoke_failed_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_not_found_error(obj)
    except Exception:
        pass
    try:
        return _deserialize_unauthorized_error(obj)
    except Exception:
        pass
    raise ValueError("Expected RevokeSubscriptionCustomerPaymentMethodError")

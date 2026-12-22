from __future__ import annotations
from typing import Any, Optional, Union
from ...subscription.customer.subscription_customer_bulk_failure_billing_key_has_schedules import SubscriptionCustomerBulkFailureBillingKeyHasSchedules, _deserialize_subscription_customer_bulk_failure_billing_key_has_schedules, _serialize_subscription_customer_bulk_failure_billing_key_has_schedules
from ...subscription.customer.subscription_customer_bulk_failure_billing_key_revoke_failed import SubscriptionCustomerBulkFailureBillingKeyRevokeFailed, _deserialize_subscription_customer_bulk_failure_billing_key_revoke_failed, _serialize_subscription_customer_bulk_failure_billing_key_revoke_failed
from ...subscription.customer.subscription_customer_bulk_failure_customer_has_invoices import SubscriptionCustomerBulkFailureCustomerHasInvoices, _deserialize_subscription_customer_bulk_failure_customer_has_invoices, _serialize_subscription_customer_bulk_failure_customer_has_invoices
from ...subscription.customer.subscription_customer_bulk_failure_customer_not_found import SubscriptionCustomerBulkFailureCustomerNotFound, _deserialize_subscription_customer_bulk_failure_customer_not_found, _serialize_subscription_customer_bulk_failure_customer_not_found
from ...subscription.customer.subscription_customer_bulk_failure_internal import SubscriptionCustomerBulkFailureInternal, _deserialize_subscription_customer_bulk_failure_internal, _serialize_subscription_customer_bulk_failure_internal

SubscriptionCustomerBulkFailure = Union[SubscriptionCustomerBulkFailureInternal, SubscriptionCustomerBulkFailureBillingKeyHasSchedules, SubscriptionCustomerBulkFailureBillingKeyRevokeFailed, SubscriptionCustomerBulkFailureCustomerHasInvoices, SubscriptionCustomerBulkFailureCustomerNotFound, dict]
"""구독 고객 일괄 처리에서 한 건을 처리하지 못한 사유
"""


def _serialize_subscription_customer_bulk_failure(obj: SubscriptionCustomerBulkFailure) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, SubscriptionCustomerBulkFailureInternal):
        return _serialize_subscription_customer_bulk_failure_internal(obj)
    if isinstance(obj, SubscriptionCustomerBulkFailureBillingKeyHasSchedules):
        return _serialize_subscription_customer_bulk_failure_billing_key_has_schedules(obj)
    if isinstance(obj, SubscriptionCustomerBulkFailureBillingKeyRevokeFailed):
        return _serialize_subscription_customer_bulk_failure_billing_key_revoke_failed(obj)
    if isinstance(obj, SubscriptionCustomerBulkFailureCustomerHasInvoices):
        return _serialize_subscription_customer_bulk_failure_customer_has_invoices(obj)
    if isinstance(obj, SubscriptionCustomerBulkFailureCustomerNotFound):
        return _serialize_subscription_customer_bulk_failure_customer_not_found(obj)


def _deserialize_subscription_customer_bulk_failure(obj: Any) -> SubscriptionCustomerBulkFailure:
    try:
        return _deserialize_subscription_customer_bulk_failure_internal(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_bulk_failure_billing_key_has_schedules(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_bulk_failure_billing_key_revoke_failed(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_bulk_failure_customer_has_invoices(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_bulk_failure_customer_not_found(obj)
    except Exception:
        pass
    raise ValueError("Expected SubscriptionCustomerBulkFailure")

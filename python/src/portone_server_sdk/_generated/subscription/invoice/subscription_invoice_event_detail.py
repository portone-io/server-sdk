from __future__ import annotations
from typing import Any, Optional, Union
from ...subscription.invoice.subscription_invoice_event_canceled import SubscriptionInvoiceEventCanceled, _deserialize_subscription_invoice_event_canceled, _serialize_subscription_invoice_event_canceled
from ...subscription.invoice.subscription_invoice_event_invoice_email_failed import SubscriptionInvoiceEventInvoiceEmailFailed, _deserialize_subscription_invoice_event_invoice_email_failed, _serialize_subscription_invoice_event_invoice_email_failed
from ...subscription.invoice.subscription_invoice_event_invoice_email_sent import SubscriptionInvoiceEventInvoiceEmailSent, _deserialize_subscription_invoice_event_invoice_email_sent, _serialize_subscription_invoice_event_invoice_email_sent
from ...subscription.invoice.subscription_invoice_event_payment_failed import SubscriptionInvoiceEventPaymentFailed, _deserialize_subscription_invoice_event_payment_failed, _serialize_subscription_invoice_event_payment_failed
from ...subscription.invoice.subscription_invoice_event_payment_method_changed import SubscriptionInvoiceEventPaymentMethodChanged, _deserialize_subscription_invoice_event_payment_method_changed, _serialize_subscription_invoice_event_payment_method_changed
from ...subscription.invoice.subscription_invoice_event_payment_refunded import SubscriptionInvoiceEventPaymentRefunded, _deserialize_subscription_invoice_event_payment_refunded, _serialize_subscription_invoice_event_payment_refunded
from ...subscription.invoice.subscription_invoice_event_payment_succeeded import SubscriptionInvoiceEventPaymentSucceeded, _deserialize_subscription_invoice_event_payment_succeeded, _serialize_subscription_invoice_event_payment_succeeded
from ...subscription.invoice.subscription_invoice_event_settled_manually import SubscriptionInvoiceEventSettledManually, _deserialize_subscription_invoice_event_settled_manually, _serialize_subscription_invoice_event_settled_manually
from ...subscription.invoice.subscription_invoice_event_zero_amount_paid import SubscriptionInvoiceEventZeroAmountPaid, _deserialize_subscription_invoice_event_zero_amount_paid, _serialize_subscription_invoice_event_zero_amount_paid

SubscriptionInvoiceEventDetail = Union[SubscriptionInvoiceEventCanceled, SubscriptionInvoiceEventInvoiceEmailFailed, SubscriptionInvoiceEventInvoiceEmailSent, SubscriptionInvoiceEventPaymentFailed, SubscriptionInvoiceEventPaymentMethodChanged, SubscriptionInvoiceEventPaymentRefunded, SubscriptionInvoiceEventPaymentSucceeded, SubscriptionInvoiceEventSettledManually, SubscriptionInvoiceEventZeroAmountPaid, dict]


def _serialize_subscription_invoice_event_detail(obj: SubscriptionInvoiceEventDetail) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, SubscriptionInvoiceEventCanceled):
        return _serialize_subscription_invoice_event_canceled(obj)
    if isinstance(obj, SubscriptionInvoiceEventInvoiceEmailFailed):
        return _serialize_subscription_invoice_event_invoice_email_failed(obj)
    if isinstance(obj, SubscriptionInvoiceEventInvoiceEmailSent):
        return _serialize_subscription_invoice_event_invoice_email_sent(obj)
    if isinstance(obj, SubscriptionInvoiceEventPaymentFailed):
        return _serialize_subscription_invoice_event_payment_failed(obj)
    if isinstance(obj, SubscriptionInvoiceEventPaymentMethodChanged):
        return _serialize_subscription_invoice_event_payment_method_changed(obj)
    if isinstance(obj, SubscriptionInvoiceEventPaymentRefunded):
        return _serialize_subscription_invoice_event_payment_refunded(obj)
    if isinstance(obj, SubscriptionInvoiceEventPaymentSucceeded):
        return _serialize_subscription_invoice_event_payment_succeeded(obj)
    if isinstance(obj, SubscriptionInvoiceEventSettledManually):
        return _serialize_subscription_invoice_event_settled_manually(obj)
    if isinstance(obj, SubscriptionInvoiceEventZeroAmountPaid):
        return _serialize_subscription_invoice_event_zero_amount_paid(obj)


def _deserialize_subscription_invoice_event_detail(obj: Any) -> SubscriptionInvoiceEventDetail:
    try:
        return _deserialize_subscription_invoice_event_canceled(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_event_invoice_email_failed(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_event_invoice_email_sent(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_event_payment_failed(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_event_payment_method_changed(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_event_payment_refunded(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_event_payment_succeeded(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_event_settled_manually(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_event_zero_amount_paid(obj)
    except Exception:
        pass
    raise ValueError("Expected SubscriptionInvoiceEventDetail")

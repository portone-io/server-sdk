from __future__ import annotations
from typing import Any, Optional, Union
from ...subscription.invoice.subscription_invoice_item_form_custom import SubscriptionInvoiceItemFormCustom, _deserialize_subscription_invoice_item_form_custom, _serialize_subscription_invoice_item_form_custom
from ...subscription.invoice.subscription_invoice_item_form_product import SubscriptionInvoiceItemFormProduct, _deserialize_subscription_invoice_item_form_product, _serialize_subscription_invoice_item_form_product

SubscriptionInvoiceItemForm = Union[SubscriptionInvoiceItemFormCustom, SubscriptionInvoiceItemFormProduct, dict]


def _serialize_subscription_invoice_item_form(obj: SubscriptionInvoiceItemForm) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, SubscriptionInvoiceItemFormCustom):
        return _serialize_subscription_invoice_item_form_custom(obj)
    if isinstance(obj, SubscriptionInvoiceItemFormProduct):
        return _serialize_subscription_invoice_item_form_product(obj)


def _deserialize_subscription_invoice_item_form(obj: Any) -> SubscriptionInvoiceItemForm:
    try:
        return _deserialize_subscription_invoice_item_form_custom(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_invoice_item_form_product(obj)
    except Exception:
        pass
    raise ValueError("Expected SubscriptionInvoiceItemForm")

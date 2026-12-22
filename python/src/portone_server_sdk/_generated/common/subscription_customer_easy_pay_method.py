from __future__ import annotations
from typing import Any, Optional, Union
from ..common.subscription_customer_easy_pay_card import SubscriptionCustomerEasyPayCard, _deserialize_subscription_customer_easy_pay_card, _serialize_subscription_customer_easy_pay_card
from ..common.subscription_customer_easy_pay_charge import SubscriptionCustomerEasyPayCharge, _deserialize_subscription_customer_easy_pay_charge, _serialize_subscription_customer_easy_pay_charge
from ..common.subscription_customer_easy_pay_transfer import SubscriptionCustomerEasyPayTransfer, _deserialize_subscription_customer_easy_pay_transfer, _serialize_subscription_customer_easy_pay_transfer

SubscriptionCustomerEasyPayMethod = Union[SubscriptionCustomerEasyPayCard, SubscriptionCustomerEasyPayCharge, SubscriptionCustomerEasyPayTransfer, dict]


def _serialize_subscription_customer_easy_pay_method(obj: SubscriptionCustomerEasyPayMethod) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, SubscriptionCustomerEasyPayCard):
        return _serialize_subscription_customer_easy_pay_card(obj)
    if isinstance(obj, SubscriptionCustomerEasyPayCharge):
        return _serialize_subscription_customer_easy_pay_charge(obj)
    if isinstance(obj, SubscriptionCustomerEasyPayTransfer):
        return _serialize_subscription_customer_easy_pay_transfer(obj)


def _deserialize_subscription_customer_easy_pay_method(obj: Any) -> SubscriptionCustomerEasyPayMethod:
    try:
        return _deserialize_subscription_customer_easy_pay_card(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_easy_pay_charge(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_customer_easy_pay_transfer(obj)
    except Exception:
        pass
    raise ValueError("Expected SubscriptionCustomerEasyPayMethod")

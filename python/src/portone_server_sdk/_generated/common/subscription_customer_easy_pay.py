from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.easy_pay_provider import EasyPayProvider, _deserialize_easy_pay_provider, _serialize_easy_pay_provider
from ..common.subscription_customer_card import SubscriptionCustomerCard, _deserialize_subscription_customer_card, _serialize_subscription_customer_card
from ..common.subscription_customer_easy_pay_method import SubscriptionCustomerEasyPayMethod, _deserialize_subscription_customer_easy_pay_method, _serialize_subscription_customer_easy_pay_method
from ..common.subscription_customer_easy_pay_method_type import SubscriptionCustomerEasyPayMethodType, _deserialize_subscription_customer_easy_pay_method_type, _serialize_subscription_customer_easy_pay_method_type

@dataclass
class SubscriptionCustomerEasyPay:
    """구독 고객 간편결제 정보
    """
    provider: Optional[EasyPayProvider] = field(default=None)
    """간편결제사

    알 수 없는 간편결제사면 없습니다.
    """
    method: Optional[SubscriptionCustomerEasyPayMethod] = field(default=None)
    """간편결제 수단

    결제사가 간편결제 수단을 주지 않았으면 없습니다.
    """
    method_type: Optional[SubscriptionCustomerEasyPayMethodType] = field(default=None)
    """하위 결제수단

    결제사가 하위 수단을 주지 않았으면 없습니다.
    """
    card: Optional[SubscriptionCustomerCard] = field(default=None)
    """카드

    하위 수단이 카드이고 결제사가 카드 정보를 준 경우에만 있습니다.
    """
    bank_name: Optional[str] = field(default=None)
    """은행 이름

    하위 수단이 계좌이고 은행 이름을 아는 경우에만 있습니다.
    """


def _serialize_subscription_customer_easy_pay(obj: SubscriptionCustomerEasyPay) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.provider is not None:
        entity["provider"] = _serialize_easy_pay_provider(obj.provider)
    if obj.method is not None:
        entity["method"] = _serialize_subscription_customer_easy_pay_method(obj.method)
    if obj.method_type is not None:
        entity["methodType"] = _serialize_subscription_customer_easy_pay_method_type(obj.method_type)
    if obj.card is not None:
        entity["card"] = _serialize_subscription_customer_card(obj.card)
    if obj.bank_name is not None:
        entity["bankName"] = obj.bank_name
    return entity


def _deserialize_subscription_customer_easy_pay(obj: Any) -> SubscriptionCustomerEasyPay:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "provider" in obj:
        provider = obj["provider"]
        provider = _deserialize_easy_pay_provider(provider)
    else:
        provider = None
    if "method" in obj:
        method = obj["method"]
        method = _deserialize_subscription_customer_easy_pay_method(method)
    else:
        method = None
    if "methodType" in obj:
        method_type = obj["methodType"]
        method_type = _deserialize_subscription_customer_easy_pay_method_type(method_type)
    else:
        method_type = None
    if "card" in obj:
        card = obj["card"]
        card = _deserialize_subscription_customer_card(card)
    else:
        card = None
    if "bankName" in obj:
        bank_name = obj["bankName"]
        if not isinstance(bank_name, str):
            raise ValueError("Expected str for bank_name")
    else:
        bank_name = None
    return SubscriptionCustomerEasyPay(provider, method, method_type, card, bank_name)

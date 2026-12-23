from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_customer_card import SubscriptionCustomerCard, _deserialize_subscription_customer_card, _serialize_subscription_customer_card

@dataclass
class SubscriptionCustomerEasyPayCard:
    """카드
    """
    """구독 고객 간편결제 수단
    """
    card: SubscriptionCustomerCard
    """카드 정보
    """


def _serialize_subscription_customer_easy_pay_card(obj: SubscriptionCustomerEasyPayCard) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "CARD"
    entity["card"] = _serialize_subscription_customer_card(obj.card)
    return entity


def _deserialize_subscription_customer_easy_pay_card(obj: Any) -> SubscriptionCustomerEasyPayCard:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "CARD":
        raise ValueError("Expected 'CARD' for type")
    if "card" not in obj:
        raise KeyError("Missing required field 'card'")
    card = obj["card"]
    card = _deserialize_subscription_customer_card(card)
    return SubscriptionCustomerEasyPayCard(card)

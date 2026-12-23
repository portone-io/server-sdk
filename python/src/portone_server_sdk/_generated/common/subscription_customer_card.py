from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerCard:
    """구독 고객 카드 정보
    """
    issuer_name: Optional[str] = field(default=None)
    """카드사 이름
    """
    number: Optional[str] = field(default=None)
    """카드 번호

    결제사가 준 마스킹된 번호입니다.
    """


def _serialize_subscription_customer_card(obj: SubscriptionCustomerCard) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.issuer_name is not None:
        entity["issuerName"] = obj.issuer_name
    if obj.number is not None:
        entity["number"] = obj.number
    return entity


def _deserialize_subscription_customer_card(obj: Any) -> SubscriptionCustomerCard:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "issuerName" in obj:
        issuer_name = obj["issuerName"]
        if not isinstance(issuer_name, str):
            raise ValueError("Expected str for issuer_name")
    else:
        issuer_name = None
    if "number" in obj:
        number = obj["number"]
        if not isinstance(number, str):
            raise ValueError("Expected str for number")
    else:
        number = None
    return SubscriptionCustomerCard(issuer_name, number)

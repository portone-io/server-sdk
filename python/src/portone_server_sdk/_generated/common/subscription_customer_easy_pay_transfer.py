from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerEasyPayTransfer:
    """계좌
    """
    """구독 고객 간편결제 수단
    """
    bank_name: Optional[str] = field(default=None)
    """은행 이름

    이름을 알 수 없는 은행이면 없습니다.
    """


def _serialize_subscription_customer_easy_pay_transfer(obj: SubscriptionCustomerEasyPayTransfer) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "TRANSFER"
    if obj.bank_name is not None:
        entity["bankName"] = obj.bank_name
    return entity


def _deserialize_subscription_customer_easy_pay_transfer(obj: Any) -> SubscriptionCustomerEasyPayTransfer:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "TRANSFER":
        raise ValueError("Expected 'TRANSFER' for type")
    if "bankName" in obj:
        bank_name = obj["bankName"]
        if not isinstance(bank_name, str):
            raise ValueError("Expected str for bank_name")
    else:
        bank_name = None
    return SubscriptionCustomerEasyPayTransfer(bank_name)

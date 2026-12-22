from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_settlement_method import SubscriptionInvoiceSettlementMethod, _deserialize_subscription_invoice_settlement_method, _serialize_subscription_invoice_settlement_method

@dataclass
class SettleSubscriptionInvoiceBody:
    """구독 인보이스 수동 완납 입력 정보
    """
    method: SubscriptionInvoiceSettlementMethod
    """완납 방법
    """
    paid_at: str
    """입금 시각

    실제로 돈을 받은 시각입니다. 지금보다 뒤일 수 없습니다.
    (RFC 3339 date-time)
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    depositor_name: Optional[str] = field(default=None)
    """입금자명

    1자 이상 256자 이하입니다.
    """
    memo: Optional[str] = field(default=None)
    """메모

    완납 처리한 경위를 남겨둘 수 있습니다.
    """


def _serialize_settle_subscription_invoice_body(obj: SettleSubscriptionInvoiceBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["method"] = _serialize_subscription_invoice_settlement_method(obj.method)
    entity["paidAt"] = obj.paid_at
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.depositor_name is not None:
        entity["depositorName"] = obj.depositor_name
    if obj.memo is not None:
        entity["memo"] = obj.memo
    return entity


def _deserialize_settle_subscription_invoice_body(obj: Any) -> SettleSubscriptionInvoiceBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "method" not in obj:
        raise KeyError("Missing required field 'method'")
    method = obj["method"]
    method = _deserialize_subscription_invoice_settlement_method(method)
    if "paidAt" not in obj:
        raise KeyError("Missing required field 'paidAt'")
    paid_at = obj["paidAt"]
    if not isinstance(paid_at, str):
        raise ValueError("Expected str for paid_at")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "depositorName" in obj:
        depositor_name = obj["depositorName"]
        if not isinstance(depositor_name, str):
            raise ValueError("Expected str for depositor_name")
    else:
        depositor_name = None
    if "memo" in obj:
        memo = obj["memo"]
        if not isinstance(memo, str):
            raise ValueError("Expected str for memo")
    else:
        memo = None
    return SettleSubscriptionInvoiceBody(method, paid_at, store_id, depositor_name, memo)

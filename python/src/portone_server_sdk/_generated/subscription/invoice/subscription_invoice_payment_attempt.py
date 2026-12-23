from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_method import SubscriptionInvoiceMethod, _deserialize_subscription_invoice_method, _serialize_subscription_invoice_method
from ...subscription.invoice.subscription_invoice_payment_trigger import SubscriptionInvoicePaymentTrigger, _deserialize_subscription_invoice_payment_trigger, _serialize_subscription_invoice_payment_trigger

@dataclass
class SubscriptionInvoicePaymentAttempt:
    """구독 인보이스 결제 시도
    """
    sequence: int
    """시도 순번

    인보이스 안에서 1부터 셉니다.
    (int32)
    """
    trigger: SubscriptionInvoicePaymentTrigger
    """시도 계기
    """
    method: Optional[SubscriptionInvoiceMethod] = field(default=None)
    """결제 수단
    """
    tx_id: Optional[str] = field(default=None)
    """포트원 거래 아이디

    조회에 실패했거나 거래가 만들어지기 전에 거절된 실패면 없습니다.
    """
    pg_tx_id: Optional[str] = field(default=None)
    """결제사 거래 아이디
    """


def _serialize_subscription_invoice_payment_attempt(obj: SubscriptionInvoicePaymentAttempt) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["sequence"] = obj.sequence
    entity["trigger"] = _serialize_subscription_invoice_payment_trigger(obj.trigger)
    if obj.method is not None:
        entity["method"] = _serialize_subscription_invoice_method(obj.method)
    if obj.tx_id is not None:
        entity["txId"] = obj.tx_id
    if obj.pg_tx_id is not None:
        entity["pgTxId"] = obj.pg_tx_id
    return entity


def _deserialize_subscription_invoice_payment_attempt(obj: Any) -> SubscriptionInvoicePaymentAttempt:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "sequence" not in obj:
        raise KeyError("Missing required field 'sequence'")
    sequence = obj["sequence"]
    if not isinstance(sequence, int):
        raise ValueError("Expected int for sequence")
    if "trigger" not in obj:
        raise KeyError("Missing required field 'trigger'")
    trigger = obj["trigger"]
    trigger = _deserialize_subscription_invoice_payment_trigger(trigger)
    if "method" in obj:
        method = obj["method"]
        method = _deserialize_subscription_invoice_method(method)
    else:
        method = None
    if "txId" in obj:
        tx_id = obj["txId"]
        if not isinstance(tx_id, str):
            raise ValueError("Expected str for tx_id")
    else:
        tx_id = None
    if "pgTxId" in obj:
        pg_tx_id = obj["pgTxId"]
        if not isinstance(pg_tx_id, str):
            raise ValueError("Expected str for pg_tx_id")
    else:
        pg_tx_id = None
    return SubscriptionInvoicePaymentAttempt(sequence, trigger, method, tx_id, pg_tx_id)

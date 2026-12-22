from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.currency import Currency, _deserialize_currency, _serialize_currency
from ..common.subscription_invoice_discount_line import SubscriptionInvoiceDiscountLine, _deserialize_subscription_invoice_discount_line, _serialize_subscription_invoice_discount_line
from ..common.subscription_invoice_item import SubscriptionInvoiceItem, _deserialize_subscription_invoice_item, _serialize_subscription_invoice_item
from ..common.subscription_invoice_method import SubscriptionInvoiceMethod, _deserialize_subscription_invoice_method, _serialize_subscription_invoice_method
from ..common.subscription_invoice_payment import SubscriptionInvoicePayment, _deserialize_subscription_invoice_payment, _serialize_subscription_invoice_payment
from ..common.subscription_invoice_settlement import SubscriptionInvoiceSettlement, _deserialize_subscription_invoice_settlement, _serialize_subscription_invoice_settlement
from ..common.subscription_invoice_source import SubscriptionInvoiceSource, _deserialize_subscription_invoice_source, _serialize_subscription_invoice_source
from ..common.subscription_invoice_status import SubscriptionInvoiceStatus, _deserialize_subscription_invoice_status, _serialize_subscription_invoice_status

@dataclass
class SubscriptionInvoice:
    """구독 인보이스
    """
    id: str
    """인보이스 아이디
    """
    subscription_id: str
    """구독 아이디
    """
    customer_id: str
    """고객 아이디
    """
    regeneration_seq: int
    """재생성 차수

    같은 회차를 다시 생성할 때마다 1씩 늘어납니다.
    (int32)
    """
    status: SubscriptionInvoiceStatus
    """인보이스 상태
    """
    source: SubscriptionInvoiceSource
    """생성 경로
    """
    billing_at: str
    """청구 일시
    (RFC 3339 date-time)
    """
    items: list[SubscriptionInvoiceItem]
    """청구 항목
    """
    discounts: list[SubscriptionInvoiceDiscountLine]
    """적용된 할인 내역
    """
    currency: Currency
    """통화
    """
    supply_amount: int
    """공급가액
    (int64)
    """
    vat_amount: int
    """부가세

    KRW에서만 계산하며 다른 통화는 0입니다. 면세 금액에는 붙지 않습니다.
    (int64)
    """
    tax_free_amount: int
    """면세 금액

    청구 총액 중 면세 금액입니다. 면세 상품이 없으면 0입니다.
    (int64)
    """
    total_amount: int
    """청구 총액
    (int64)
    """
    method: SubscriptionInvoiceMethod
    """결제 수단
    """
    is_test: bool
    """테스트 여부

    인보이스를 발행한 시점 고객의 테스트 여부입니다.
    """
    created_at: str
    """생성 시각
    (RFC 3339 date-time)
    """
    updated_at: str
    """수정 시각
    (RFC 3339 date-time)
    """
    sequence: Optional[int] = field(default=None)
    """청구 회차

    수동 청구로 만든 인보이스에는 없습니다.
    (int32)
    """
    payment: Optional[SubscriptionInvoicePayment] = field(default=None)
    """결제 정보

    결제를 시도하기 전이거나 0원 청구, 수동 완납이면 없습니다.
    """
    settlement: Optional[SubscriptionInvoiceSettlement] = field(default=None)
    """수동 완납 정보

    수동 완납한 인보이스에만 존재합니다.
    """
    customer_name: Optional[str] = field(default=None)
    """고객 이름

    목록·단건 조회에서만 존재합니다.
    """
    memo: Optional[str] = field(default=None)
    """메모
    """
    paid_at: Optional[str] = field(default=None)
    """결제 완료 시각
    (RFC 3339 date-time)
    """
    canceled_at: Optional[str] = field(default=None)
    """취소 시각
    (RFC 3339 date-time)
    """


def _serialize_subscription_invoice(obj: SubscriptionInvoice) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["subscriptionId"] = obj.subscription_id
    entity["customerId"] = obj.customer_id
    entity["regenerationSeq"] = obj.regeneration_seq
    entity["status"] = _serialize_subscription_invoice_status(obj.status)
    entity["source"] = _serialize_subscription_invoice_source(obj.source)
    entity["billingAt"] = obj.billing_at
    entity["items"] = list(map(_serialize_subscription_invoice_item, obj.items))
    entity["discounts"] = list(map(_serialize_subscription_invoice_discount_line, obj.discounts))
    entity["currency"] = _serialize_currency(obj.currency)
    entity["supplyAmount"] = obj.supply_amount
    entity["vatAmount"] = obj.vat_amount
    entity["taxFreeAmount"] = obj.tax_free_amount
    entity["totalAmount"] = obj.total_amount
    entity["method"] = _serialize_subscription_invoice_method(obj.method)
    entity["isTest"] = obj.is_test
    entity["createdAt"] = obj.created_at
    entity["updatedAt"] = obj.updated_at
    if obj.sequence is not None:
        entity["sequence"] = obj.sequence
    if obj.payment is not None:
        entity["payment"] = _serialize_subscription_invoice_payment(obj.payment)
    if obj.settlement is not None:
        entity["settlement"] = _serialize_subscription_invoice_settlement(obj.settlement)
    if obj.customer_name is not None:
        entity["customerName"] = obj.customer_name
    if obj.memo is not None:
        entity["memo"] = obj.memo
    if obj.paid_at is not None:
        entity["paidAt"] = obj.paid_at
    if obj.canceled_at is not None:
        entity["canceledAt"] = obj.canceled_at
    return entity


def _deserialize_subscription_invoice(obj: Any) -> SubscriptionInvoice:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
    if "subscriptionId" not in obj:
        raise KeyError("Missing required field 'subscriptionId'")
    subscription_id = obj["subscriptionId"]
    if not isinstance(subscription_id, str):
        raise ValueError("Expected str for subscription_id")
    if "customerId" not in obj:
        raise KeyError("Missing required field 'customerId'")
    customer_id = obj["customerId"]
    if not isinstance(customer_id, str):
        raise ValueError("Expected str for customer_id")
    if "regenerationSeq" not in obj:
        raise KeyError("Missing required field 'regenerationSeq'")
    regeneration_seq = obj["regenerationSeq"]
    if not isinstance(regeneration_seq, int):
        raise ValueError("Expected int for regeneration_seq")
    if "status" not in obj:
        raise KeyError("Missing required field 'status'")
    status = obj["status"]
    status = _deserialize_subscription_invoice_status(status)
    if "source" not in obj:
        raise KeyError("Missing required field 'source'")
    source = obj["source"]
    source = _deserialize_subscription_invoice_source(source)
    if "billingAt" not in obj:
        raise KeyError("Missing required field 'billingAt'")
    billing_at = obj["billingAt"]
    if not isinstance(billing_at, str):
        raise ValueError("Expected str for billing_at")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_invoice_item(item)
        items[i] = item
    if "discounts" not in obj:
        raise KeyError("Missing required field 'discounts'")
    discounts = obj["discounts"]
    if not isinstance(discounts, list):
        raise ValueError("Expected list for discounts")
    for i, item in enumerate(discounts):
        item = _deserialize_subscription_invoice_discount_line(item)
        discounts[i] = item
    if "currency" not in obj:
        raise KeyError("Missing required field 'currency'")
    currency = obj["currency"]
    currency = _deserialize_currency(currency)
    if "supplyAmount" not in obj:
        raise KeyError("Missing required field 'supplyAmount'")
    supply_amount = obj["supplyAmount"]
    if not isinstance(supply_amount, int):
        raise ValueError("Expected int for supply_amount")
    if "vatAmount" not in obj:
        raise KeyError("Missing required field 'vatAmount'")
    vat_amount = obj["vatAmount"]
    if not isinstance(vat_amount, int):
        raise ValueError("Expected int for vat_amount")
    if "taxFreeAmount" not in obj:
        raise KeyError("Missing required field 'taxFreeAmount'")
    tax_free_amount = obj["taxFreeAmount"]
    if not isinstance(tax_free_amount, int):
        raise ValueError("Expected int for tax_free_amount")
    if "totalAmount" not in obj:
        raise KeyError("Missing required field 'totalAmount'")
    total_amount = obj["totalAmount"]
    if not isinstance(total_amount, int):
        raise ValueError("Expected int for total_amount")
    if "method" not in obj:
        raise KeyError("Missing required field 'method'")
    method = obj["method"]
    method = _deserialize_subscription_invoice_method(method)
    if "isTest" not in obj:
        raise KeyError("Missing required field 'isTest'")
    is_test = obj["isTest"]
    if not isinstance(is_test, bool):
        raise ValueError("Expected bool for is_test")
    if "createdAt" not in obj:
        raise KeyError("Missing required field 'createdAt'")
    created_at = obj["createdAt"]
    if not isinstance(created_at, str):
        raise ValueError("Expected str for created_at")
    if "updatedAt" not in obj:
        raise KeyError("Missing required field 'updatedAt'")
    updated_at = obj["updatedAt"]
    if not isinstance(updated_at, str):
        raise ValueError("Expected str for updated_at")
    if "sequence" in obj:
        sequence = obj["sequence"]
        if not isinstance(sequence, int):
            raise ValueError("Expected int for sequence")
    else:
        sequence = None
    if "payment" in obj:
        payment = obj["payment"]
        payment = _deserialize_subscription_invoice_payment(payment)
    else:
        payment = None
    if "settlement" in obj:
        settlement = obj["settlement"]
        settlement = _deserialize_subscription_invoice_settlement(settlement)
    else:
        settlement = None
    if "customerName" in obj:
        customer_name = obj["customerName"]
        if not isinstance(customer_name, str):
            raise ValueError("Expected str for customer_name")
    else:
        customer_name = None
    if "memo" in obj:
        memo = obj["memo"]
        if not isinstance(memo, str):
            raise ValueError("Expected str for memo")
    else:
        memo = None
    if "paidAt" in obj:
        paid_at = obj["paidAt"]
        if not isinstance(paid_at, str):
            raise ValueError("Expected str for paid_at")
    else:
        paid_at = None
    if "canceledAt" in obj:
        canceled_at = obj["canceledAt"]
        if not isinstance(canceled_at, str):
            raise ValueError("Expected str for canceled_at")
    else:
        canceled_at = None
    return SubscriptionInvoice(id, subscription_id, customer_id, regeneration_seq, status, source, billing_at, items, discounts, currency, supply_amount, vat_amount, tax_free_amount, total_amount, method, is_test, created_at, updated_at, sequence, payment, settlement, customer_name, memo, paid_at, canceled_at)

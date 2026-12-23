from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.currency import Currency, _deserialize_currency, _serialize_currency
from ...common.subscription_invoice_payment_failure_reason import SubscriptionInvoicePaymentFailureReason, _deserialize_subscription_invoice_payment_failure_reason, _serialize_subscription_invoice_payment_failure_reason
from ...subscription.invoice.subscription_invoice_timestamp_type import SubscriptionInvoiceTimestampType, _deserialize_subscription_invoice_timestamp_type, _serialize_subscription_invoice_timestamp_type

@dataclass
class SubscriptionInvoiceFilterInput:
    """구독 인보이스 조회 조건

    번호·고객명 검색도 기간 안에서 찾습니다.
    """
    timestamp_type: Optional[SubscriptionInvoiceTimestampType] = field(default=None)
    """조회 기준 시점

    미입력 시 생성 일시 기준입니다.
    """
    from_: Optional[str] = field(default=None)
    """조회 시작 일시

    미입력 시 조회 종료 일시가 속한 달의 1일(KST)입니다.
    (RFC 3339 date-time)
    """
    to: Optional[str] = field(default=None)
    """조회 종료 일시

    미입력 시 현재입니다.
    (RFC 3339 date-time)
    """
    currencies: Optional[list[Currency]] = field(default=None)
    """통화 리스트
    """
    invoice_id: Optional[str] = field(default=None)
    """인보이스 아이디
    """
    customer_id: Optional[str] = field(default=None)
    """고객 아이디
    """
    subscription_id: Optional[str] = field(default=None)
    """구독 아이디
    """
    product_id: Optional[str] = field(default=None)
    """상품 아이디

    청구 시점 항목에 이 상품이 있는 인보이스를 조회합니다. 상품 없이 입력한 수동 청구 항목은 해당하지 않습니다.
    """
    customer_name: Optional[str] = field(default=None)
    """고객 이름

    부분 일치이며 2글자 이상 입력합니다.
    """
    is_test: Optional[bool] = field(default=None)
    """테스트 인보이스 여부

    true면 테스트 인보이스만, 미입력이거나 false면 라이브 인보이스만 조회합니다.
    """
    failure_reasons: Optional[list[SubscriptionInvoicePaymentFailureReason]] = field(default=None)
    """결제 실패 사유 리스트

    결제 실패 상태 인보이스를 마지막 실패 사유로 거릅니다. 다른 상태의 인보이스에는 적용되지 않습니다. 다건 조회에서 인보이스 상태 리스트를 입력했다면 결제 실패 상태가 포함되어야 합니다.
    """


def _serialize_subscription_invoice_filter_input(obj: SubscriptionInvoiceFilterInput) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.timestamp_type is not None:
        entity["timestampType"] = _serialize_subscription_invoice_timestamp_type(obj.timestamp_type)
    if obj.from_ is not None:
        entity["from"] = obj.from_
    if obj.to is not None:
        entity["to"] = obj.to
    if obj.currencies is not None:
        entity["currencies"] = list(map(_serialize_currency, obj.currencies))
    if obj.invoice_id is not None:
        entity["invoiceId"] = obj.invoice_id
    if obj.customer_id is not None:
        entity["customerId"] = obj.customer_id
    if obj.subscription_id is not None:
        entity["subscriptionId"] = obj.subscription_id
    if obj.product_id is not None:
        entity["productId"] = obj.product_id
    if obj.customer_name is not None:
        entity["customerName"] = obj.customer_name
    if obj.is_test is not None:
        entity["isTest"] = obj.is_test
    if obj.failure_reasons is not None:
        entity["failureReasons"] = list(map(_serialize_subscription_invoice_payment_failure_reason, obj.failure_reasons))
    return entity


def _deserialize_subscription_invoice_filter_input(obj: Any) -> SubscriptionInvoiceFilterInput:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "timestampType" in obj:
        timestamp_type = obj["timestampType"]
        timestamp_type = _deserialize_subscription_invoice_timestamp_type(timestamp_type)
    else:
        timestamp_type = None
    if "from" in obj:
        from_ = obj["from"]
        if not isinstance(from_, str):
            raise ValueError("Expected str for from_")
    else:
        from_ = None
    if "to" in obj:
        to = obj["to"]
        if not isinstance(to, str):
            raise ValueError("Expected str for to")
    else:
        to = None
    if "currencies" in obj:
        currencies = obj["currencies"]
        if not isinstance(currencies, list):
            raise ValueError("Expected list for currencies")
        for i, item in enumerate(currencies):
            item = _deserialize_currency(item)
            currencies[i] = item
    else:
        currencies = None
    if "invoiceId" in obj:
        invoice_id = obj["invoiceId"]
        if not isinstance(invoice_id, str):
            raise ValueError("Expected str for invoice_id")
    else:
        invoice_id = None
    if "customerId" in obj:
        customer_id = obj["customerId"]
        if not isinstance(customer_id, str):
            raise ValueError("Expected str for customer_id")
    else:
        customer_id = None
    if "subscriptionId" in obj:
        subscription_id = obj["subscriptionId"]
        if not isinstance(subscription_id, str):
            raise ValueError("Expected str for subscription_id")
    else:
        subscription_id = None
    if "productId" in obj:
        product_id = obj["productId"]
        if not isinstance(product_id, str):
            raise ValueError("Expected str for product_id")
    else:
        product_id = None
    if "customerName" in obj:
        customer_name = obj["customerName"]
        if not isinstance(customer_name, str):
            raise ValueError("Expected str for customer_name")
    else:
        customer_name = None
    if "isTest" in obj:
        is_test = obj["isTest"]
        if not isinstance(is_test, bool):
            raise ValueError("Expected bool for is_test")
    else:
        is_test = None
    if "failureReasons" in obj:
        failure_reasons = obj["failureReasons"]
        if not isinstance(failure_reasons, list):
            raise ValueError("Expected list for failure_reasons")
        for i, item in enumerate(failure_reasons):
            item = _deserialize_subscription_invoice_payment_failure_reason(item)
            failure_reasons[i] = item
    else:
        failure_reasons = None
    return SubscriptionInvoiceFilterInput(timestamp_type, from_, to, currencies, invoice_id, customer_id, subscription_id, product_id, customer_name, is_test, failure_reasons)

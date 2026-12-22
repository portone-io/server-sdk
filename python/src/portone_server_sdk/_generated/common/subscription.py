from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.currency import Currency, _deserialize_currency, _serialize_currency
from ..common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ..common.subscription_discount_usage import SubscriptionDiscountUsage, _deserialize_subscription_discount_usage, _serialize_subscription_discount_usage
from ..common.subscription_end_reason import SubscriptionEndReason, _deserialize_subscription_end_reason, _serialize_subscription_end_reason
from ..common.subscription_interval import SubscriptionInterval, _deserialize_subscription_interval, _serialize_subscription_interval
from ..common.subscription_invoice_email_locale import SubscriptionInvoiceEmailLocale, _deserialize_subscription_invoice_email_locale, _serialize_subscription_invoice_email_locale
from ..common.subscription_item import SubscriptionItem, _deserialize_subscription_item, _serialize_subscription_item
from ..common.subscription_payment_options import SubscriptionPaymentOptions, _deserialize_subscription_payment_options, _serialize_subscription_payment_options
from ..common.subscription_status import SubscriptionStatus, _deserialize_subscription_status, _serialize_subscription_status

@dataclass
class Subscription:
    """구독
    """
    id: str
    """구독 아이디

    고객사가 직접 부여하거나 미입력 시 자동 생성됩니다.
    """
    customer_id: str
    """고객 아이디

    청구에는 이 고객의 현재 빌링키를 사용합니다.
    """
    items: list[SubscriptionItem]
    """구독 항목
    """
    currency: Currency
    """통화

    청구 통화입니다. 담긴 상품들의 통화와 같고, 시작한 구독은 통화가 바뀌지 않습니다.
    """
    discounts: list[SubscriptionDiscountUsage]
    """붙어 있는 할인
    """
    send_invoice_email: bool
    """인보이스 메일 발송 여부
    """
    status: SubscriptionStatus
    """구독 상태
    """
    metadata: Map_String
    """사용자 정의 데이터
    """
    payment_options: SubscriptionPaymentOptions
    """결제 옵션
    """
    created_at: str
    """생성 시각
    (RFC 3339 date-time)
    """
    updated_at: str
    """수정 시각
    (RFC 3339 date-time)
    """
    interval: Optional[SubscriptionInterval] = field(default=None)
    """청구 주기

    담긴 정기 상품들의 공통 주기입니다. 일회성 상품만 담긴 구독에는 없습니다.
    """
    bill_start_date: Optional[str] = field(default=None)
    """청구 시작일

    구독 시작일이자 청구 기준일의 최초 출처입니다. 사전 등록한 구독은 구독 등록이 끝난 날로 정해지며, 그 전에는 없습니다.
    (yyyy-MM-dd)
    """
    end_date: Optional[str] = field(default=None)
    """구독 종료일

    구독이 끝나는 날입니다. 이날과 그 뒤로는 청구하지 않고, 이날이 되면 구독을 종료합니다. 없으면 무기한입니다.
    (yyyy-MM-dd)
    """
    anchor_date: Optional[str] = field(default=None)
    """청구 기준일

    이후 회차를 계산하는 기준입니다. 정기결제일을 옮기면 이 값이 바뀝니다. 사전 등록한 구독은 구독 등록 전에는 없습니다.
    (yyyy-MM-dd)
    """
    anchor_time: Optional[str] = field(default=None)
    """청구 기준 시각

    구독을 만든 시각(사전 등록한 구독은 구독 등록이 끝난 시각)으로 정해지며 고객사가 입력하지 않습니다. 구독 등록 전에는 없습니다.
    """
    last_billed_at: Optional[str] = field(default=None)
    """마지막 청구 시각
    (RFC 3339 date-time)
    """
    next_billing_at: Optional[str] = field(default=None)
    """다음 청구 예정 시각

    일시중지·종료 상태이거나 사전 등록 후 구독 등록 전이면 없습니다.
    (RFC 3339 date-time)
    """
    ended_at: Optional[str] = field(default=None)
    """종료 시각
    (RFC 3339 date-time)
    """
    end_reason: Optional[SubscriptionEndReason] = field(default=None)
    """종료 사유
    """
    is_test: Optional[bool] = field(default=None)
    """테스트 여부

    고객이 테스트 채널 빌링키를 쓰면 true입니다. 고객이 빌링키를 등록한 적이 없으면 없습니다.
    """
    memo: Optional[str] = field(default=None)
    """메모

    고객사 내부 메모입니다.
    """
    invoice_email_locale: Optional[SubscriptionInvoiceEmailLocale] = field(default=None)
    """인보이스 메일 언어

    지정하지 않았으면 없습니다. 이때 메일은 한국어로 보냅니다.
    """


def _serialize_subscription(obj: Subscription) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["customerId"] = obj.customer_id
    entity["items"] = list(map(_serialize_subscription_item, obj.items))
    entity["currency"] = _serialize_currency(obj.currency)
    entity["discounts"] = list(map(_serialize_subscription_discount_usage, obj.discounts))
    entity["sendInvoiceEmail"] = obj.send_invoice_email
    entity["status"] = _serialize_subscription_status(obj.status)
    entity["metadata"] = _serialize_map_string(obj.metadata)
    entity["paymentOptions"] = _serialize_subscription_payment_options(obj.payment_options)
    entity["createdAt"] = obj.created_at
    entity["updatedAt"] = obj.updated_at
    if obj.interval is not None:
        entity["interval"] = _serialize_subscription_interval(obj.interval)
    if obj.bill_start_date is not None:
        entity["billStartDate"] = obj.bill_start_date
    if obj.end_date is not None:
        entity["endDate"] = obj.end_date
    if obj.anchor_date is not None:
        entity["anchorDate"] = obj.anchor_date
    if obj.anchor_time is not None:
        entity["anchorTime"] = obj.anchor_time
    if obj.last_billed_at is not None:
        entity["lastBilledAt"] = obj.last_billed_at
    if obj.next_billing_at is not None:
        entity["nextBillingAt"] = obj.next_billing_at
    if obj.ended_at is not None:
        entity["endedAt"] = obj.ended_at
    if obj.end_reason is not None:
        entity["endReason"] = _serialize_subscription_end_reason(obj.end_reason)
    if obj.is_test is not None:
        entity["isTest"] = obj.is_test
    if obj.memo is not None:
        entity["memo"] = obj.memo
    if obj.invoice_email_locale is not None:
        entity["invoiceEmailLocale"] = _serialize_subscription_invoice_email_locale(obj.invoice_email_locale)
    return entity


def _deserialize_subscription(obj: Any) -> Subscription:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
    if "customerId" not in obj:
        raise KeyError("Missing required field 'customerId'")
    customer_id = obj["customerId"]
    if not isinstance(customer_id, str):
        raise ValueError("Expected str for customer_id")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_item(item)
        items[i] = item
    if "currency" not in obj:
        raise KeyError("Missing required field 'currency'")
    currency = obj["currency"]
    currency = _deserialize_currency(currency)
    if "discounts" not in obj:
        raise KeyError("Missing required field 'discounts'")
    discounts = obj["discounts"]
    if not isinstance(discounts, list):
        raise ValueError("Expected list for discounts")
    for i, item in enumerate(discounts):
        item = _deserialize_subscription_discount_usage(item)
        discounts[i] = item
    if "sendInvoiceEmail" not in obj:
        raise KeyError("Missing required field 'sendInvoiceEmail'")
    send_invoice_email = obj["sendInvoiceEmail"]
    if not isinstance(send_invoice_email, bool):
        raise ValueError("Expected bool for send_invoice_email")
    if "status" not in obj:
        raise KeyError("Missing required field 'status'")
    status = obj["status"]
    status = _deserialize_subscription_status(status)
    if "metadata" not in obj:
        raise KeyError("Missing required field 'metadata'")
    metadata = obj["metadata"]
    metadata = _deserialize_map_string(metadata)
    if "paymentOptions" not in obj:
        raise KeyError("Missing required field 'paymentOptions'")
    payment_options = obj["paymentOptions"]
    payment_options = _deserialize_subscription_payment_options(payment_options)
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
    if "interval" in obj:
        interval = obj["interval"]
        interval = _deserialize_subscription_interval(interval)
    else:
        interval = None
    if "billStartDate" in obj:
        bill_start_date = obj["billStartDate"]
        if not isinstance(bill_start_date, str):
            raise ValueError("Expected str for bill_start_date")
    else:
        bill_start_date = None
    if "endDate" in obj:
        end_date = obj["endDate"]
        if not isinstance(end_date, str):
            raise ValueError("Expected str for end_date")
    else:
        end_date = None
    if "anchorDate" in obj:
        anchor_date = obj["anchorDate"]
        if not isinstance(anchor_date, str):
            raise ValueError("Expected str for anchor_date")
    else:
        anchor_date = None
    if "anchorTime" in obj:
        anchor_time = obj["anchorTime"]
        if not isinstance(anchor_time, str):
            raise ValueError("Expected str for anchor_time")
    else:
        anchor_time = None
    if "lastBilledAt" in obj:
        last_billed_at = obj["lastBilledAt"]
        if not isinstance(last_billed_at, str):
            raise ValueError("Expected str for last_billed_at")
    else:
        last_billed_at = None
    if "nextBillingAt" in obj:
        next_billing_at = obj["nextBillingAt"]
        if not isinstance(next_billing_at, str):
            raise ValueError("Expected str for next_billing_at")
    else:
        next_billing_at = None
    if "endedAt" in obj:
        ended_at = obj["endedAt"]
        if not isinstance(ended_at, str):
            raise ValueError("Expected str for ended_at")
    else:
        ended_at = None
    if "endReason" in obj:
        end_reason = obj["endReason"]
        end_reason = _deserialize_subscription_end_reason(end_reason)
    else:
        end_reason = None
    if "isTest" in obj:
        is_test = obj["isTest"]
        if not isinstance(is_test, bool):
            raise ValueError("Expected bool for is_test")
    else:
        is_test = None
    if "memo" in obj:
        memo = obj["memo"]
        if not isinstance(memo, str):
            raise ValueError("Expected str for memo")
    else:
        memo = None
    if "invoiceEmailLocale" in obj:
        invoice_email_locale = obj["invoiceEmailLocale"]
        invoice_email_locale = _deserialize_subscription_invoice_email_locale(invoice_email_locale)
    else:
        invoice_email_locale = None
    return Subscription(id, customer_id, items, currency, discounts, send_invoice_email, status, metadata, payment_options, created_at, updated_at, interval, bill_start_date, end_date, anchor_date, anchor_time, last_billed_at, next_billing_at, ended_at, end_reason, is_test, memo, invoice_email_locale)

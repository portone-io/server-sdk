from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ..common.subscription_discount_application import SubscriptionDiscountApplication, _deserialize_subscription_discount_application, _serialize_subscription_discount_application
from ..common.subscription_invoice_email_locale import SubscriptionInvoiceEmailLocale, _deserialize_subscription_invoice_email_locale, _serialize_subscription_invoice_email_locale
from ..common.subscription_item import SubscriptionItem, _deserialize_subscription_item, _serialize_subscription_item
from ..common.subscription_payment_options import SubscriptionPaymentOptions, _deserialize_subscription_payment_options, _serialize_subscription_payment_options

@dataclass
class CreateSubscriptionBody:
    """구독 생성 입력 정보
    """
    customer_id: str
    """고객 아이디
    """
    items: list[SubscriptionItem]
    """구독 항목

    정기 과금 상품이 하나 이상 있어야 합니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    id: Optional[str] = field(default=None)
    """구독 아이디

    미입력 시 자동 생성됩니다.
    """
    discounts: Optional[list[SubscriptionDiscountApplication]] = field(default=None)
    """붙일 할인

    할인마다 적용 범위와 지속 방식을 정합니다.
    """
    bill_start_date: Optional[str] = field(default=None)
    """청구 시작일

    미입력 시 오늘입니다. 지난 날짜는 입력할 수 없습니다.
    (yyyy-MM-dd)
    """
    end_date: Optional[str] = field(default=None)
    """구독 종료일

    구독이 끝나는 날로, 청구 시작일보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. 미입력 시 무기한입니다.
    (yyyy-MM-dd)
    """
    send_invoice_email: Optional[bool] = field(default=None)
    """인보이스 메일 발송 여부

    미입력 시 고객 이메일이 있으면 발송합니다.
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터
    """
    payment_options: Optional[SubscriptionPaymentOptions] = field(default=None)
    """결제 옵션

    매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
    """
    memo: Optional[str] = field(default=None)
    """메모

    고객사 내부 메모입니다.
    """
    invoice_email_locale: Optional[SubscriptionInvoiceEmailLocale] = field(default=None)
    """인보이스 메일 언어

    결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.
    """


def _serialize_create_subscription_body(obj: CreateSubscriptionBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["customerId"] = obj.customer_id
    entity["items"] = list(map(_serialize_subscription_item, obj.items))
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.id is not None:
        entity["id"] = obj.id
    if obj.discounts is not None:
        entity["discounts"] = list(map(_serialize_subscription_discount_application, obj.discounts))
    if obj.bill_start_date is not None:
        entity["billStartDate"] = obj.bill_start_date
    if obj.end_date is not None:
        entity["endDate"] = obj.end_date
    if obj.send_invoice_email is not None:
        entity["sendInvoiceEmail"] = obj.send_invoice_email
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    if obj.payment_options is not None:
        entity["paymentOptions"] = _serialize_subscription_payment_options(obj.payment_options)
    if obj.memo is not None:
        entity["memo"] = obj.memo
    if obj.invoice_email_locale is not None:
        entity["invoiceEmailLocale"] = _serialize_subscription_invoice_email_locale(obj.invoice_email_locale)
    return entity


def _deserialize_create_subscription_body(obj: Any) -> CreateSubscriptionBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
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
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "id" in obj:
        id = obj["id"]
        if not isinstance(id, str):
            raise ValueError("Expected str for id")
    else:
        id = None
    if "discounts" in obj:
        discounts = obj["discounts"]
        if not isinstance(discounts, list):
            raise ValueError("Expected list for discounts")
        for i, item in enumerate(discounts):
            item = _deserialize_subscription_discount_application(item)
            discounts[i] = item
    else:
        discounts = None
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
    if "sendInvoiceEmail" in obj:
        send_invoice_email = obj["sendInvoiceEmail"]
        if not isinstance(send_invoice_email, bool):
            raise ValueError("Expected bool for send_invoice_email")
    else:
        send_invoice_email = None
    if "metadata" in obj:
        metadata = obj["metadata"]
        metadata = _deserialize_map_string(metadata)
    else:
        metadata = None
    if "paymentOptions" in obj:
        payment_options = obj["paymentOptions"]
        payment_options = _deserialize_subscription_payment_options(payment_options)
    else:
        payment_options = None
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
    return CreateSubscriptionBody(customer_id, items, store_id, id, discounts, bill_start_date, end_date, send_invoice_email, metadata, payment_options, memo, invoice_email_locale)

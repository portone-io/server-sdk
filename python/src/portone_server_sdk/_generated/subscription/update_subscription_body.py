from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ..common.subscription_invoice_email_locale import SubscriptionInvoiceEmailLocale, _deserialize_subscription_invoice_email_locale, _serialize_subscription_invoice_email_locale
from ..common.subscription_item import SubscriptionItem, _deserialize_subscription_item, _serialize_subscription_item
from ..subscription.update_subscription_body_payment_options import UpdateSubscriptionBodyPaymentOptions, _deserialize_update_subscription_body_payment_options, _serialize_update_subscription_body_payment_options

@dataclass
class UpdateSubscriptionBody:
    """구독 수정 입력 정보

    입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    items: Optional[list[SubscriptionItem]] = field(default=None)
    """구독 항목

    전체 교체입니다. 추가·삭제·수량 변경을 한 번에 보냅니다. 정기 과금 상품이 하나 이상 있어야 하고, 담긴 정기 상품들의 청구 주기와 담긴 상품들의 통화가 같아야 합니다. 시작한 구독은 청구 주기나 통화가 다른 상품으로 바꿀 수 없고, 사전 등록 상태(구독 등록 전)에서는 새 상품의 청구 주기와 통화를 따릅니다. 통화가 바뀔 때 통화가 다른 정액 할인이 붙어 있으면 바꿀 수 없으니 할인을 먼저 떼어야 합니다. 일회성 상품은 첫 회차에만 청구되므로, 첫 회차를 청구한 뒤에는 일회성 상품을 새로 담을 수 없습니다.
    """
    end_date: Optional[str] = field(default=None)
    """구독 종료일

    구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. null을 보내면 무기한이 됩니다.
    (yyyy-MM-dd)
    """
    send_invoice_email: Optional[bool] = field(default=None)
    """인보이스 메일 발송 여부

    null을 보내도 무시됩니다.
    """
    next_billing_date: Optional[str] = field(default=None)
    """다음 청구일

    정기결제일을 옮깁니다. 오늘보다 뒤이고 종료일보다 앞이어야 하며, 지정한 날짜가 새 청구 기준일이 됩니다. 기준 시각과 회차 번호는 유지됩니다. 사전 등록한 구독은 구독 등록 전에 지정할 수 없습니다. null을 보내도 무시됩니다.
    (yyyy-MM-dd)
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터

    입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
    """
    payment_options: Optional[UpdateSubscriptionBodyPaymentOptions] = field(default=None)
    """결제 옵션

    입력한 필드만 고치고, null을 보낸 필드는 지웁니다. 다음 결제와 실패한 인보이스의 재시도부터 반영됩니다. 고객에게 등록된 결제수단이 있으면 고친 값으로 결제할 수 있는지 미리 확인하고, 결제할 수 없으면 수정하지 않습니다. 결제 옵션 자체에 null을 보내면 무시됩니다.
    """
    memo: Optional[str] = field(default=None)
    """메모

    고객사 내부 메모입니다. null을 보내면 지웁니다.
    """
    invoice_email_locale: Optional[SubscriptionInvoiceEmailLocale] = field(default=None)
    """인보이스 메일 언어

    다음에 보내는 결제 결과 메일부터 반영됩니다. null을 보내면 지우고, 이후 메일은 한국어로 보냅니다.
    """


def _serialize_update_subscription_body(obj: UpdateSubscriptionBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.items is not None:
        entity["items"] = list(map(_serialize_subscription_item, obj.items))
    if obj.end_date is not None:
        entity["endDate"] = obj.end_date
    if obj.send_invoice_email is not None:
        entity["sendInvoiceEmail"] = obj.send_invoice_email
    if obj.next_billing_date is not None:
        entity["nextBillingDate"] = obj.next_billing_date
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    if obj.payment_options is not None:
        entity["paymentOptions"] = _serialize_update_subscription_body_payment_options(obj.payment_options)
    if obj.memo is not None:
        entity["memo"] = obj.memo
    if obj.invoice_email_locale is not None:
        entity["invoiceEmailLocale"] = _serialize_subscription_invoice_email_locale(obj.invoice_email_locale)
    return entity


def _deserialize_update_subscription_body(obj: Any) -> UpdateSubscriptionBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "items" in obj:
        items = obj["items"]
        if not isinstance(items, list):
            raise ValueError("Expected list for items")
        for i, item in enumerate(items):
            item = _deserialize_subscription_item(item)
            items[i] = item
    else:
        items = None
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
    if "nextBillingDate" in obj:
        next_billing_date = obj["nextBillingDate"]
        if not isinstance(next_billing_date, str):
            raise ValueError("Expected str for next_billing_date")
    else:
        next_billing_date = None
    if "metadata" in obj:
        metadata = obj["metadata"]
        metadata = _deserialize_map_string(metadata)
    else:
        metadata = None
    if "paymentOptions" in obj:
        payment_options = obj["paymentOptions"]
        payment_options = _deserialize_update_subscription_body_payment_options(payment_options)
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
    return UpdateSubscriptionBody(store_id, items, end_date, send_invoice_email, next_billing_date, metadata, payment_options, memo, invoice_email_locale)

from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.invoice.subscription_invoice_item_form import SubscriptionInvoiceItemForm, _deserialize_subscription_invoice_item_form, _serialize_subscription_invoice_item_form

@dataclass
class CreateSubscriptionInvoiceBody:
    """구독 인보이스 수동 청구 입력 정보
    """
    subscription_id: str
    """구독 아이디
    """
    items: list[SubscriptionInvoiceItemForm]
    """청구 항목

    등록된 상품이나 임의 항목을 담을 수 있습니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    memo: Optional[str] = field(default=None)
    """메모
    """


def _serialize_create_subscription_invoice_body(obj: CreateSubscriptionInvoiceBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["subscriptionId"] = obj.subscription_id
    entity["items"] = list(map(_serialize_subscription_invoice_item_form, obj.items))
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.memo is not None:
        entity["memo"] = obj.memo
    return entity


def _deserialize_create_subscription_invoice_body(obj: Any) -> CreateSubscriptionInvoiceBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "subscriptionId" not in obj:
        raise KeyError("Missing required field 'subscriptionId'")
    subscription_id = obj["subscriptionId"]
    if not isinstance(subscription_id, str):
        raise ValueError("Expected str for subscription_id")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_invoice_item_form(item)
        items[i] = item
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "memo" in obj:
        memo = obj["memo"]
        if not isinstance(memo, str):
            raise ValueError("Expected str for memo")
    else:
        memo = None
    return CreateSubscriptionInvoiceBody(subscription_id, items, store_id, memo)

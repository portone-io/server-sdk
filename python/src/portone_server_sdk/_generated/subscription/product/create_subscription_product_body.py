from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.currency import Currency, _deserialize_currency, _serialize_currency
from ...common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ...common.subscription_interval import SubscriptionInterval, _deserialize_subscription_interval, _serialize_subscription_interval
from ...subscription.product.subscription_product_pricing_type import SubscriptionProductPricingType, _deserialize_subscription_product_pricing_type, _serialize_subscription_product_pricing_type
from ...common.subscription_product_tax_type import SubscriptionProductTaxType, _deserialize_subscription_product_tax_type, _serialize_subscription_product_tax_type

@dataclass
class CreateSubscriptionProductBody:
    """구독 상품 생성 입력 정보
    """
    name: str
    """상품명
    """
    pricing_type: SubscriptionProductPricingType
    """과금 유형
    """
    amount: int
    """상품 가격
    (int64)
    """
    currency: Currency
    """통화

    KRW, USD, JPY만 지원합니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    id: Optional[str] = field(default=None)
    """상품 아이디

    미입력 시 자동 생성됩니다.
    """
    description: Optional[str] = field(default=None)
    """상품 설명
    """
    interval: Optional[SubscriptionInterval] = field(default=None)
    """청구 주기

    정기 과금 상품에만 입력합니다.
    """
    tax_type: Optional[SubscriptionProductTaxType] = field(default=None)
    """과세 구분

    미입력 시 과세입니다.
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터
    """


def _serialize_create_subscription_product_body(obj: CreateSubscriptionProductBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["name"] = obj.name
    entity["pricingType"] = _serialize_subscription_product_pricing_type(obj.pricing_type)
    entity["amount"] = obj.amount
    entity["currency"] = _serialize_currency(obj.currency)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.id is not None:
        entity["id"] = obj.id
    if obj.description is not None:
        entity["description"] = obj.description
    if obj.interval is not None:
        entity["interval"] = _serialize_subscription_interval(obj.interval)
    if obj.tax_type is not None:
        entity["taxType"] = _serialize_subscription_product_tax_type(obj.tax_type)
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    return entity


def _deserialize_create_subscription_product_body(obj: Any) -> CreateSubscriptionProductBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "name" not in obj:
        raise KeyError("Missing required field 'name'")
    name = obj["name"]
    if not isinstance(name, str):
        raise ValueError("Expected str for name")
    if "pricingType" not in obj:
        raise KeyError("Missing required field 'pricingType'")
    pricing_type = obj["pricingType"]
    pricing_type = _deserialize_subscription_product_pricing_type(pricing_type)
    if "amount" not in obj:
        raise KeyError("Missing required field 'amount'")
    amount = obj["amount"]
    if not isinstance(amount, int):
        raise ValueError("Expected int for amount")
    if "currency" not in obj:
        raise KeyError("Missing required field 'currency'")
    currency = obj["currency"]
    currency = _deserialize_currency(currency)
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
    if "description" in obj:
        description = obj["description"]
        if not isinstance(description, str):
            raise ValueError("Expected str for description")
    else:
        description = None
    if "interval" in obj:
        interval = obj["interval"]
        interval = _deserialize_subscription_interval(interval)
    else:
        interval = None
    if "taxType" in obj:
        tax_type = obj["taxType"]
        tax_type = _deserialize_subscription_product_tax_type(tax_type)
    else:
        tax_type = None
    if "metadata" in obj:
        metadata = obj["metadata"]
        metadata = _deserialize_map_string(metadata)
    else:
        metadata = None
    return CreateSubscriptionProductBody(name, pricing_type, amount, currency, store_id, id, description, interval, tax_type, metadata)

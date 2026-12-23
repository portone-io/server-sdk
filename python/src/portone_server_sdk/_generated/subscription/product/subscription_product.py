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
class SubscriptionProduct:
    """구독 상품
    """
    id: str
    """상품 아이디

    고객사가 직접 부여하거나 미입력 시 자동 생성됩니다.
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
    """
    tax_type: SubscriptionProductTaxType
    """과세 구분

    변경하면 이후에 생성되는 인보이스부터 반영됩니다.
    """
    billing_paused: bool
    """청구 중지 여부

    청구가 중지된 상품이 담긴 구독은 해당 회차를 청구하지 않습니다.
    """
    archived: bool
    """보관 여부

    보관된 상품은 새 구독에 담을 수 없고, 기존 구독의 청구는 유지됩니다.
    """
    active_subscription_count: int
    """활성 구독 수

    이 상품이 담긴 활성 상태 구독의 수입니다.
    (int64)
    """
    metadata: Map_String
    """사용자 정의 데이터
    """
    created_at: str
    """생성 시각
    (RFC 3339 date-time)
    """
    updated_at: str
    """수정 시각
    (RFC 3339 date-time)
    """
    description: Optional[str] = field(default=None)
    """상품 설명
    """
    interval: Optional[SubscriptionInterval] = field(default=None)
    """청구 주기

    정기 과금 상품에만 존재합니다.
    """


def _serialize_subscription_product(obj: SubscriptionProduct) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["name"] = obj.name
    entity["pricingType"] = _serialize_subscription_product_pricing_type(obj.pricing_type)
    entity["amount"] = obj.amount
    entity["currency"] = _serialize_currency(obj.currency)
    entity["taxType"] = _serialize_subscription_product_tax_type(obj.tax_type)
    entity["billingPaused"] = obj.billing_paused
    entity["archived"] = obj.archived
    entity["activeSubscriptionCount"] = obj.active_subscription_count
    entity["metadata"] = _serialize_map_string(obj.metadata)
    entity["createdAt"] = obj.created_at
    entity["updatedAt"] = obj.updated_at
    if obj.description is not None:
        entity["description"] = obj.description
    if obj.interval is not None:
        entity["interval"] = _serialize_subscription_interval(obj.interval)
    return entity


def _deserialize_subscription_product(obj: Any) -> SubscriptionProduct:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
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
    if "taxType" not in obj:
        raise KeyError("Missing required field 'taxType'")
    tax_type = obj["taxType"]
    tax_type = _deserialize_subscription_product_tax_type(tax_type)
    if "billingPaused" not in obj:
        raise KeyError("Missing required field 'billingPaused'")
    billing_paused = obj["billingPaused"]
    if not isinstance(billing_paused, bool):
        raise ValueError("Expected bool for billing_paused")
    if "archived" not in obj:
        raise KeyError("Missing required field 'archived'")
    archived = obj["archived"]
    if not isinstance(archived, bool):
        raise ValueError("Expected bool for archived")
    if "activeSubscriptionCount" not in obj:
        raise KeyError("Missing required field 'activeSubscriptionCount'")
    active_subscription_count = obj["activeSubscriptionCount"]
    if not isinstance(active_subscription_count, int):
        raise ValueError("Expected int for active_subscription_count")
    if "metadata" not in obj:
        raise KeyError("Missing required field 'metadata'")
    metadata = obj["metadata"]
    metadata = _deserialize_map_string(metadata)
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
    return SubscriptionProduct(id, name, pricing_type, amount, currency, tax_type, billing_paused, archived, active_subscription_count, metadata, created_at, updated_at, description, interval)

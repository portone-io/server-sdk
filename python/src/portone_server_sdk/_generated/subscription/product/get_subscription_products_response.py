from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.page_info import PageInfo, _deserialize_page_info, _serialize_page_info
from ...subscription.product.subscription_product import SubscriptionProduct, _deserialize_subscription_product, _serialize_subscription_product
from ...subscription.product.subscription_product_pricing_type_count import SubscriptionProductPricingTypeCount, _deserialize_subscription_product_pricing_type_count, _serialize_subscription_product_pricing_type_count

@dataclass
class GetSubscriptionProductsResponse:
    """구독 상품 다건 조회 성공 응답
    """
    items: list[SubscriptionProduct]
    """조회된 구독 상품 리스트
    """
    page: PageInfo
    """페이지 정보
    """
    pricing_type_counts: list[SubscriptionProductPricingTypeCount]
    """과금 유형별 상품 수

    과금 유형 리스트 조건만 제외한 나머지 조건에 맞는 상품을 과금 유형별로 센 값입니다.
    """


def _serialize_get_subscription_products_response(obj: GetSubscriptionProductsResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["items"] = list(map(_serialize_subscription_product, obj.items))
    entity["page"] = _serialize_page_info(obj.page)
    entity["pricingTypeCounts"] = list(map(_serialize_subscription_product_pricing_type_count, obj.pricing_type_counts))
    return entity


def _deserialize_get_subscription_products_response(obj: Any) -> GetSubscriptionProductsResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_product(item)
        items[i] = item
    if "page" not in obj:
        raise KeyError("Missing required field 'page'")
    page = obj["page"]
    page = _deserialize_page_info(page)
    if "pricingTypeCounts" not in obj:
        raise KeyError("Missing required field 'pricingTypeCounts'")
    pricing_type_counts = obj["pricingTypeCounts"]
    if not isinstance(pricing_type_counts, list):
        raise ValueError("Expected list for pricing_type_counts")
    for i, item in enumerate(pricing_type_counts):
        item = _deserialize_subscription_product_pricing_type_count(item)
        pricing_type_counts[i] = item
    return GetSubscriptionProductsResponse(items, page, pricing_type_counts)

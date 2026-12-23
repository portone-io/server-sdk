from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ...common.sort_order import SortOrder, _deserialize_sort_order, _serialize_sort_order
from ...subscription.product.subscription_product_pricing_type import SubscriptionProductPricingType, _deserialize_subscription_product_pricing_type, _serialize_subscription_product_pricing_type
from ...subscription.product.subscription_product_sort_by import SubscriptionProductSortBy, _deserialize_subscription_product_sort_by, _serialize_subscription_product_sort_by
from ...common.subscription_product_tax_type import SubscriptionProductTaxType, _deserialize_subscription_product_tax_type, _serialize_subscription_product_tax_type

@dataclass
class GetSubscriptionProductsBody:
    """구독 상품 다건 조회 입력 정보
    """
    page: PageInput
    """페이지 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    archived: Optional[bool] = field(default=None)
    """보관한 상품 포함 여부

    미입력이거나 true면 보관한 상품도 포함해 조회하고, false면 보관하지 않은 상품만 조회합니다.
    """
    archived_only: Optional[bool] = field(default=None)
    """보관한 상품만 조회 여부

    true면 보관한 상품만 조회하며, 보관한 상품 포함 여부 입력은 무시합니다.
    """
    pricing_types: Optional[list[SubscriptionProductPricingType]] = field(default=None)
    """과금 유형 리스트

    미입력 시 모든 과금 유형을 조회합니다.
    """
    tax_types: Optional[list[SubscriptionProductTaxType]] = field(default=None)
    """과세 구분 리스트

    미입력 시 모든 과세 구분을 조회합니다.
    """
    billing_paused: Optional[bool] = field(default=None)
    """청구 중지 여부

    true면 청구가 중지된 상품만, false면 청구 중인 상품만 조회합니다. 미입력 시 모두 조회합니다.
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터

    입력한 key-value가 모두 일치하는 상품만 조회합니다.
    """
    sort_by: Optional[SubscriptionProductSortBy] = field(default=None)
    """정렬 기준

    미입력 시 생성 일시입니다. 값이 같은 상품은 생성 일시 내림차순으로 정렬합니다.
    """
    sort_order: Optional[SortOrder] = field(default=None)
    """정렬 방향

    미입력 시 내림차순입니다.
    """


def _serialize_get_subscription_products_body(obj: GetSubscriptionProductsBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["page"] = _serialize_page_input(obj.page)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.archived is not None:
        entity["archived"] = obj.archived
    if obj.archived_only is not None:
        entity["archivedOnly"] = obj.archived_only
    if obj.pricing_types is not None:
        entity["pricingTypes"] = list(map(_serialize_subscription_product_pricing_type, obj.pricing_types))
    if obj.tax_types is not None:
        entity["taxTypes"] = list(map(_serialize_subscription_product_tax_type, obj.tax_types))
    if obj.billing_paused is not None:
        entity["billingPaused"] = obj.billing_paused
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    if obj.sort_by is not None:
        entity["sortBy"] = _serialize_subscription_product_sort_by(obj.sort_by)
    if obj.sort_order is not None:
        entity["sortOrder"] = _serialize_sort_order(obj.sort_order)
    return entity


def _deserialize_get_subscription_products_body(obj: Any) -> GetSubscriptionProductsBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "page" not in obj:
        raise KeyError("Missing required field 'page'")
    page = obj["page"]
    page = _deserialize_page_input(page)
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "archived" in obj:
        archived = obj["archived"]
        if not isinstance(archived, bool):
            raise ValueError("Expected bool for archived")
    else:
        archived = None
    if "archivedOnly" in obj:
        archived_only = obj["archivedOnly"]
        if not isinstance(archived_only, bool):
            raise ValueError("Expected bool for archived_only")
    else:
        archived_only = None
    if "pricingTypes" in obj:
        pricing_types = obj["pricingTypes"]
        if not isinstance(pricing_types, list):
            raise ValueError("Expected list for pricing_types")
        for i, item in enumerate(pricing_types):
            item = _deserialize_subscription_product_pricing_type(item)
            pricing_types[i] = item
    else:
        pricing_types = None
    if "taxTypes" in obj:
        tax_types = obj["taxTypes"]
        if not isinstance(tax_types, list):
            raise ValueError("Expected list for tax_types")
        for i, item in enumerate(tax_types):
            item = _deserialize_subscription_product_tax_type(item)
            tax_types[i] = item
    else:
        tax_types = None
    if "billingPaused" in obj:
        billing_paused = obj["billingPaused"]
        if not isinstance(billing_paused, bool):
            raise ValueError("Expected bool for billing_paused")
    else:
        billing_paused = None
    if "metadata" in obj:
        metadata = obj["metadata"]
        metadata = _deserialize_map_string(metadata)
    else:
        metadata = None
    if "sortBy" in obj:
        sort_by = obj["sortBy"]
        sort_by = _deserialize_subscription_product_sort_by(sort_by)
    else:
        sort_by = None
    if "sortOrder" in obj:
        sort_order = obj["sortOrder"]
        sort_order = _deserialize_sort_order(sort_order)
    else:
        sort_order = None
    return GetSubscriptionProductsBody(page, store_id, archived, archived_only, pricing_types, tax_types, billing_paused, metadata, sort_by, sort_order)

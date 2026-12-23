from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ..common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ..common.sort_order import SortOrder, _deserialize_sort_order, _serialize_sort_order
from ..common.subscription_interval_unit import SubscriptionIntervalUnit, _deserialize_subscription_interval_unit, _serialize_subscription_interval_unit
from ..subscription.subscription_latest_invoice_status_filter import SubscriptionLatestInvoiceStatusFilter, _deserialize_subscription_latest_invoice_status_filter, _serialize_subscription_latest_invoice_status_filter
from ..subscription.subscription_sort_by import SubscriptionSortBy, _deserialize_subscription_sort_by, _serialize_subscription_sort_by
from ..common.subscription_status import SubscriptionStatus, _deserialize_subscription_status, _serialize_subscription_status

@dataclass
class GetSubscriptionsBody:
    """구독 다건 조회 입력 정보
    """
    page: PageInput
    """페이지 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    status: Optional[SubscriptionStatus] = field(default=None)
    """구독 상태

    구독 상태 리스트와 함께 입력할 수 없습니다.
    """
    customer_id: Optional[str] = field(default=None)
    """고객 아이디
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터

    입력한 key-value가 모두 일치하는 구독만 조회합니다.
    """
    statuses: Optional[list[SubscriptionStatus]] = field(default=None)
    """구독 상태 리스트

    미입력 시 모든 상태를 조회합니다. 구독 상태와 함께 입력할 수 없습니다.
    """
    interval_units: Optional[list[SubscriptionIntervalUnit]] = field(default=None)
    """청구 주기 단위 리스트

    미입력 시 모든 청구 주기를 조회합니다. 청구 주기가 없는 구독은 이 조건을 입력하면 조회되지 않습니다.
    """
    latest_invoice_statuses: Optional[list[SubscriptionLatestInvoiceStatusFilter]] = field(default=None)
    """마지막 인보이스 상태 리스트

    미입력 시 마지막 인보이스 상태와 관계없이 조회합니다.
    """
    sort_by: Optional[SubscriptionSortBy] = field(default=None)
    """정렬 기준

    미입력 시 생성 일시입니다. 값이 없는 구독은 정렬 방향과 관계없이 맨 뒤에 오고, 값이 같은 구독은 생성 일시 내림차순으로 정렬합니다.
    """
    sort_order: Optional[SortOrder] = field(default=None)
    """정렬 방향

    미입력 시 내림차순입니다.
    """


def _serialize_get_subscriptions_body(obj: GetSubscriptionsBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["page"] = _serialize_page_input(obj.page)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.status is not None:
        entity["status"] = _serialize_subscription_status(obj.status)
    if obj.customer_id is not None:
        entity["customerId"] = obj.customer_id
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    if obj.statuses is not None:
        entity["statuses"] = list(map(_serialize_subscription_status, obj.statuses))
    if obj.interval_units is not None:
        entity["intervalUnits"] = list(map(_serialize_subscription_interval_unit, obj.interval_units))
    if obj.latest_invoice_statuses is not None:
        entity["latestInvoiceStatuses"] = list(map(_serialize_subscription_latest_invoice_status_filter, obj.latest_invoice_statuses))
    if obj.sort_by is not None:
        entity["sortBy"] = _serialize_subscription_sort_by(obj.sort_by)
    if obj.sort_order is not None:
        entity["sortOrder"] = _serialize_sort_order(obj.sort_order)
    return entity


def _deserialize_get_subscriptions_body(obj: Any) -> GetSubscriptionsBody:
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
    if "status" in obj:
        status = obj["status"]
        status = _deserialize_subscription_status(status)
    else:
        status = None
    if "customerId" in obj:
        customer_id = obj["customerId"]
        if not isinstance(customer_id, str):
            raise ValueError("Expected str for customer_id")
    else:
        customer_id = None
    if "metadata" in obj:
        metadata = obj["metadata"]
        metadata = _deserialize_map_string(metadata)
    else:
        metadata = None
    if "statuses" in obj:
        statuses = obj["statuses"]
        if not isinstance(statuses, list):
            raise ValueError("Expected list for statuses")
        for i, item in enumerate(statuses):
            item = _deserialize_subscription_status(item)
            statuses[i] = item
    else:
        statuses = None
    if "intervalUnits" in obj:
        interval_units = obj["intervalUnits"]
        if not isinstance(interval_units, list):
            raise ValueError("Expected list for interval_units")
        for i, item in enumerate(interval_units):
            item = _deserialize_subscription_interval_unit(item)
            interval_units[i] = item
    else:
        interval_units = None
    if "latestInvoiceStatuses" in obj:
        latest_invoice_statuses = obj["latestInvoiceStatuses"]
        if not isinstance(latest_invoice_statuses, list):
            raise ValueError("Expected list for latest_invoice_statuses")
        for i, item in enumerate(latest_invoice_statuses):
            item = _deserialize_subscription_latest_invoice_status_filter(item)
            latest_invoice_statuses[i] = item
    else:
        latest_invoice_statuses = None
    if "sortBy" in obj:
        sort_by = obj["sortBy"]
        sort_by = _deserialize_subscription_sort_by(sort_by)
    else:
        sort_by = None
    if "sortOrder" in obj:
        sort_order = obj["sortOrder"]
        sort_order = _deserialize_sort_order(sort_order)
    else:
        sort_order = None
    return GetSubscriptionsBody(page, store_id, status, customer_id, metadata, statuses, interval_units, latest_invoice_statuses, sort_by, sort_order)

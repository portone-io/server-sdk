from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ..common.subscription_interval_unit import SubscriptionIntervalUnit, _deserialize_subscription_interval_unit, _serialize_subscription_interval_unit
from ..subscription.subscription_latest_invoice_status_filter import SubscriptionLatestInvoiceStatusFilter, _deserialize_subscription_latest_invoice_status_filter, _serialize_subscription_latest_invoice_status_filter

@dataclass
class GetSubscriptionStatsBody:
    """구독 집계 조회 입력 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    customer_id: Optional[str] = field(default=None)
    """고객 아이디
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터

    입력한 key-value가 모두 일치하는 구독만 셉니다.
    """
    interval_units: Optional[list[SubscriptionIntervalUnit]] = field(default=None)
    """청구 주기 단위 리스트

    미입력 시 모든 청구 주기를 셉니다. 청구 주기가 없는 구독은 이 조건을 입력하면 세지 않습니다.
    """
    latest_invoice_statuses: Optional[list[SubscriptionLatestInvoiceStatusFilter]] = field(default=None)
    """마지막 인보이스 상태 리스트

    미입력 시 마지막 인보이스 상태와 관계없이 셉니다.
    """


def _serialize_get_subscription_stats_body(obj: GetSubscriptionStatsBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.customer_id is not None:
        entity["customerId"] = obj.customer_id
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    if obj.interval_units is not None:
        entity["intervalUnits"] = list(map(_serialize_subscription_interval_unit, obj.interval_units))
    if obj.latest_invoice_statuses is not None:
        entity["latestInvoiceStatuses"] = list(map(_serialize_subscription_latest_invoice_status_filter, obj.latest_invoice_statuses))
    return entity


def _deserialize_get_subscription_stats_body(obj: Any) -> GetSubscriptionStatsBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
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
    return GetSubscriptionStatsBody(store_id, customer_id, metadata, interval_units, latest_invoice_statuses)

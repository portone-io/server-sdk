from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..subscription.subscription_status_count import SubscriptionStatusCount, _deserialize_subscription_status_count, _serialize_subscription_status_count

@dataclass
class GetSubscriptionStatsResponse:
    """구독 집계 조회 성공 응답
    """
    status_counts: list[SubscriptionStatusCount]
    """상태별 건수

    모든 구독 상태가 하나씩 담깁니다. 해당하는 구독이 없는 상태의 건수는 0입니다.
    """


def _serialize_get_subscription_stats_response(obj: GetSubscriptionStatsResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["statusCounts"] = list(map(_serialize_subscription_status_count, obj.status_counts))
    return entity


def _deserialize_get_subscription_stats_response(obj: Any) -> GetSubscriptionStatsResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "statusCounts" not in obj:
        raise KeyError("Missing required field 'statusCounts'")
    status_counts = obj["statusCounts"]
    if not isinstance(status_counts, list):
        raise ValueError("Expected list for status_counts")
    for i, item in enumerate(status_counts):
        item = _deserialize_subscription_status_count(item)
        status_counts[i] = item
    return GetSubscriptionStatsResponse(status_counts)

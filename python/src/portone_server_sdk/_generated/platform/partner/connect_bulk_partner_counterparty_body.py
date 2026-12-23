from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...platform.platform_partner_filter_input import PlatformPartnerFilterInput, _deserialize_platform_partner_filter_input, _serialize_platform_partner_filter_input

@dataclass
class ConnectBulkPartnerCounterpartyBody:
    """파트너 일괄 거래처 연동 요청 정보

    파트너들을 일괄 거래처 연동합니다. 팝빌 자동 가입이 진행되니 거래처 연동 전 파트너에게 안내가 필요합니다.
    """
    filter: Optional[PlatformPartnerFilterInput] = field(default=None)
    """일괄 거래처 연동할 파트너 조건 필터
    """


def _serialize_connect_bulk_partner_counterparty_body(obj: ConnectBulkPartnerCounterpartyBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.filter is not None:
        entity["filter"] = _serialize_platform_partner_filter_input(obj.filter)
    return entity


def _deserialize_connect_bulk_partner_counterparty_body(obj: Any) -> ConnectBulkPartnerCounterpartyBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "filter" in obj:
        filter = obj["filter"]
        filter = _deserialize_platform_partner_filter_input(filter)
    else:
        filter = None
    return ConnectBulkPartnerCounterpartyBody(filter)

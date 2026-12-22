from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.currency import Currency, _deserialize_currency, _serialize_currency
from ...subscription.invoice.subscription_invoice_currency_summary import SubscriptionInvoiceCurrencySummary, _deserialize_subscription_invoice_currency_summary, _serialize_subscription_invoice_currency_summary
from ...subscription.invoice.subscription_invoice_status_count import SubscriptionInvoiceStatusCount, _deserialize_subscription_invoice_status_count, _serialize_subscription_invoice_status_count

@dataclass
class GetSubscriptionInvoiceStatsResponse:
    """구독 인보이스 집계 조회 성공 응답
    """
    status_counts: list[SubscriptionInvoiceStatusCount]
    """상태별 건수
    """
    currency_summaries: list[SubscriptionInvoiceCurrencySummary]
    """통화별 집계
    """
    available_currencies: list[Currency]
    """상점 구독의 통화 리스트

    통화 조건의 선택지로 씁니다.
    """


def _serialize_get_subscription_invoice_stats_response(obj: GetSubscriptionInvoiceStatsResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["statusCounts"] = list(map(_serialize_subscription_invoice_status_count, obj.status_counts))
    entity["currencySummaries"] = list(map(_serialize_subscription_invoice_currency_summary, obj.currency_summaries))
    entity["availableCurrencies"] = list(map(_serialize_currency, obj.available_currencies))
    return entity


def _deserialize_get_subscription_invoice_stats_response(obj: Any) -> GetSubscriptionInvoiceStatsResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "statusCounts" not in obj:
        raise KeyError("Missing required field 'statusCounts'")
    status_counts = obj["statusCounts"]
    if not isinstance(status_counts, list):
        raise ValueError("Expected list for status_counts")
    for i, item in enumerate(status_counts):
        item = _deserialize_subscription_invoice_status_count(item)
        status_counts[i] = item
    if "currencySummaries" not in obj:
        raise KeyError("Missing required field 'currencySummaries'")
    currency_summaries = obj["currencySummaries"]
    if not isinstance(currency_summaries, list):
        raise ValueError("Expected list for currency_summaries")
    for i, item in enumerate(currency_summaries):
        item = _deserialize_subscription_invoice_currency_summary(item)
        currency_summaries[i] = item
    if "availableCurrencies" not in obj:
        raise KeyError("Missing required field 'availableCurrencies'")
    available_currencies = obj["availableCurrencies"]
    if not isinstance(available_currencies, list):
        raise ValueError("Expected list for available_currencies")
    for i, item in enumerate(available_currencies):
        item = _deserialize_currency(item)
        available_currencies[i] = item
    return GetSubscriptionInvoiceStatsResponse(status_counts, currency_summaries, available_currencies)

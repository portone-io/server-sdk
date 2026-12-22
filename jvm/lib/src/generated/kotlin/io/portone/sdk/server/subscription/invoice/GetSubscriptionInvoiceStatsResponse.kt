package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.Currency
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceCurrencySummary
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceStatusCount
import kotlinx.serialization.Serializable

/** 구독 인보이스 집계 조회 성공 응답 */
@Serializable
public data class GetSubscriptionInvoiceStatsResponse(
  /** 상태별 건수 */
  val statusCounts: List<SubscriptionInvoiceStatusCount>,
  /** 통화별 집계 */
  val currencySummaries: List<SubscriptionInvoiceCurrencySummary>,
  /**
   * 상점 구독의 통화 리스트
   *
   * 통화 조건의 선택지로 씁니다.
   */
  val availableCurrencies: List<Currency>,
)



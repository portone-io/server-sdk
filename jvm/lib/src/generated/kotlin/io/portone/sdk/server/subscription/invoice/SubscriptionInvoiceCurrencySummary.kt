package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.Currency
import kotlinx.serialization.Serializable

/** 구독 인보이스 통화별 집계 */
@Serializable
public data class SubscriptionInvoiceCurrencySummary(
  /** 통화 */
  val currency: Currency,
  /** 건수 */
  val count: Long,
  /** 청구 총액 합 */
  val totalAmount: Long,
  /**
   * 결제 금액 합
   *
   * 결제 완료·수동 완납 인보이스의 금액 합입니다.
   */
  val paidAmount: Long,
)



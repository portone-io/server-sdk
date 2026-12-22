package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Currency
import io.portone.sdk.server.common.SubscriptionInvoiceDiscountLine
import io.portone.sdk.server.common.SubscriptionInvoiceItem
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlinx.serialization.Serializable

/** 다음 인보이스 미리보기 결과 */
@Serializable
public data class SubscriptionInvoicePreview(
  /** 청구 예정 일시 */
  val billingAt: @Serializable(InstantSerializer::class) Instant,
  /** 청구 회차 */
  val sequence: Int,
  /** 청구 항목 */
  val items: List<SubscriptionInvoiceItem>,
  /** 적용될 할인 내역 */
  val discounts: List<SubscriptionInvoiceDiscountLine>,
  /** 통화 */
  val currency: Currency,
  /** 공급가액 */
  val supplyAmount: Long,
  /** 부가세 */
  val vatAmount: Long,
  /**
   * 면세 금액
   *
   * 청구 총액 중 면세 금액입니다. 면세 상품이 없으면 0입니다.
   */
  val taxFreeAmount: Long,
  /** 청구 총액 */
  val totalAmount: Long,
)



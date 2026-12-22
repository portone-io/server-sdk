package io.portone.sdk.server.common

import io.portone.sdk.server.common.SubscriptionDiscountType
import kotlin.Array
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 인보이스 할인 내역
 *
 * 인보이스 발행 시점의 할인 조건을 그대로 담습니다. 원본 할인이 이후에 바뀌어도 변하지 않습니다.
 */
@Serializable
public data class SubscriptionInvoiceDiscountLine(
  /** 할인 아이디 */
  val discountId: String,
  /** 할인명 */
  val name: String,
  /** 할인 유형 */
  val type: SubscriptionDiscountType,
  /** 할인 값 */
  val value: Long,
  /**
   * 적용 대상 상품 아이디
   *
   * 인보이스 전체에 적용된 할인이면 비어 있습니다.
   */
  val productIds: List<String>,
  /** 실제 깎인 금액 */
  val discountAmount: Long,
)



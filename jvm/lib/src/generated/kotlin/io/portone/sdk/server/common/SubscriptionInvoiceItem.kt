package io.portone.sdk.server.common

import io.portone.sdk.server.common.SubscriptionProductTaxType
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 인보이스 항목 */
@Serializable
public data class SubscriptionInvoiceItem(
  /**
   * 상품 아이디
   *
   * 수동 청구로 추가한 임의 항목에는 없습니다.
   */
  val productId: String? = null,
  /** 항목명 */
  val name: String,
  /** 단가 */
  val unitPrice: Long,
  /** 수량 */
  val quantity: Int,
  /**
   * 항목 금액
   *
   * 단가와 수량을 곱한 금액입니다.
   */
  val amount: Long,
  /**
   * 과세 구분
   *
   * 인보이스 발행 시점 상품의 과세 구분입니다. 수동 청구로 추가한 임의 항목은 과세입니다.
   */
  val taxType: SubscriptionProductTaxType,
)



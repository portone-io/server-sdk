package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Country
import io.portone.sdk.server.common.Locale
import io.portone.sdk.server.common.PaymentProductType
import kotlin.String
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonObject

/**
 * 구독 결제 옵션 수정 입력
 *
 * 입력한 필드만 고칩니다. null을 보내면 그 필드를 지웁니다.
 */
@Serializable
public data class UpdateSubscriptionBodyPaymentOptions(
  /**
   * 결제 시 사용할 언어
   *
   * 엑심베이의 경우 필수 입력입니다.
   */
  val locale: Locale? = null,
  /** 상품 유형 */
  val productType: PaymentProductType? = null,
  /** 할부 개월 수 */
  val installmentMonth: Int? = null,
  /** 무이자 할부 이자를 고객사가 부담할지 여부 */
  val useFreeInterestFromMerchant: Boolean? = null,
  /** 카드 포인트 사용 여부 */
  val useCardPoint: Boolean? = null,
  /** 결제 국가 */
  val country: Country? = null,
  val bypass: JsonObject? = null,
  /** 사용자 지정 데이터 */
  val customData: String? = null,
)



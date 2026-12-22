package io.portone.sdk.server.subscription.product

import io.portone.sdk.server.common.Currency
import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.SubscriptionInterval
import io.portone.sdk.server.common.SubscriptionProductTaxType
import io.portone.sdk.server.subscription.product.SubscriptionProductPricingType
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 상품 생성 입력 정보 */
@Serializable
internal data class CreateSubscriptionProductBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /**
   * 상품 아이디
   *
   * 미입력 시 자동 생성됩니다.
   */
  val id: String? = null,
  /** 상품명 */
  val name: String,
  /** 상품 설명 */
  val description: String? = null,
  /** 과금 유형 */
  val pricingType: SubscriptionProductPricingType,
  /**
   * 청구 주기
   *
   * 정기 과금 상품에만 입력합니다.
   */
  val interval: SubscriptionInterval? = null,
  /** 상품 가격 */
  val amount: Long,
  /**
   * 통화
   *
   * KRW, USD, JPY만 지원합니다.
   */
  val currency: Currency,
  /**
   * 과세 구분
   *
   * 미입력 시 과세입니다.
   */
  val taxType: SubscriptionProductTaxType? = null,
  /** 사용자 정의 데이터 */
  val metadata: Map_String? = null,
)



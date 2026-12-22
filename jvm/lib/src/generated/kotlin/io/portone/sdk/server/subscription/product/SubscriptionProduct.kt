package io.portone.sdk.server.subscription.product

import io.portone.sdk.server.common.Currency
import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.SubscriptionInterval
import io.portone.sdk.server.common.SubscriptionProductTaxType
import io.portone.sdk.server.serializers.InstantSerializer
import io.portone.sdk.server.subscription.product.SubscriptionProductPricingType
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 상품 */
@Serializable
public data class SubscriptionProduct(
  /**
   * 상품 아이디
   *
   * 고객사가 직접 부여하거나 미입력 시 자동 생성됩니다.
   */
  val id: String,
  /** 상품명 */
  val name: String,
  /** 상품 설명 */
  val description: String? = null,
  /** 과금 유형 */
  val pricingType: SubscriptionProductPricingType,
  /**
   * 청구 주기
   *
   * 정기 과금 상품에만 존재합니다.
   */
  val interval: SubscriptionInterval? = null,
  /** 상품 가격 */
  val amount: Long,
  /** 통화 */
  val currency: Currency,
  /**
   * 과세 구분
   *
   * 변경하면 이후에 생성되는 인보이스부터 반영됩니다.
   */
  val taxType: SubscriptionProductTaxType,
  /**
   * 청구 중지 여부
   *
   * 청구가 중지된 상품이 담긴 구독은 해당 회차를 청구하지 않습니다.
   */
  val billingPaused: Boolean,
  /**
   * 보관 여부
   *
   * 보관된 상품은 새 구독에 담을 수 없고, 기존 구독의 청구는 유지됩니다.
   */
  val archived: Boolean,
  /**
   * 활성 구독 수
   *
   * 이 상품이 담긴 활성 상태 구독의 수입니다.
   */
  val activeSubscriptionCount: Long,
  /** 사용자 정의 데이터 */
  val metadata: Map_String,
  /** 생성 시각 */
  val createdAt: @Serializable(InstantSerializer::class) Instant,
  /** 수정 시각 */
  val updatedAt: @Serializable(InstantSerializer::class) Instant,
)



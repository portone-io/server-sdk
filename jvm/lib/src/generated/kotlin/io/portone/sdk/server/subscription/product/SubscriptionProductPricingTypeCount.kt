package io.portone.sdk.server.subscription.product

import io.portone.sdk.server.subscription.product.SubscriptionProductPricingType
import kotlinx.serialization.Serializable

/** 구독 상품 과금 유형별 건수 */
@Serializable
public data class SubscriptionProductPricingTypeCount(
  /** 과금 유형 */
  val pricingType: SubscriptionProductPricingType,
  /** 상품 수 */
  val count: Long,
)



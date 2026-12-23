package io.portone.sdk.server.subscription.discount

import io.portone.sdk.server.subscription.discount.SubscriptionDiscount
import kotlinx.serialization.Serializable

/** 구독 할인 생성 성공 응답 */
@Serializable
public data class CreateSubscriptionDiscountResponse(
  /** 생성된 구독 할인 */
  val discount: SubscriptionDiscount,
)



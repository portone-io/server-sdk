package io.portone.sdk.server.subscription.discount

import io.portone.sdk.server.subscription.discount.SubscriptionDiscount
import kotlinx.serialization.Serializable

/** 구독 할인 수정 성공 응답 */
@Serializable
public data class UpdateSubscriptionDiscountResponse(
  /** 수정된 구독 할인 */
  val discount: SubscriptionDiscount,
)



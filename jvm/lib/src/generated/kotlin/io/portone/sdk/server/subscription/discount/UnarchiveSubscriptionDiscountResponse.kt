package io.portone.sdk.server.subscription.discount

import io.portone.sdk.server.subscription.discount.SubscriptionDiscount
import kotlinx.serialization.Serializable

/** 구독 할인 보관 해제 성공 응답 */
@Serializable
public data class UnarchiveSubscriptionDiscountResponse(
  /** 반영된 구독 할인 */
  val discount: SubscriptionDiscount,
)



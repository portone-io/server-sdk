package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.SubscriptionDiscountUsage
import kotlinx.serialization.Serializable

/** 구독에 붙은 할인 조회 성공 응답 */
@Serializable
public data class GetSubscriptionDiscountUsagesResponse(
  /** 붙어 있는 할인 */
  val items: List<SubscriptionDiscountUsage>,
)



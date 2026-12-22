package io.portone.sdk.server.subscription.discount

import io.portone.sdk.server.common.PageInfo
import io.portone.sdk.server.subscription.discount.SubscriptionDiscount
import kotlinx.serialization.Serializable

/** 구독 할인 다건 조회 성공 응답 */
@Serializable
public data class GetSubscriptionDiscountsResponse(
  /** 조회된 구독 할인 리스트 */
  val items: List<SubscriptionDiscount>,
  /** 페이지 정보 */
  val page: PageInfo,
)



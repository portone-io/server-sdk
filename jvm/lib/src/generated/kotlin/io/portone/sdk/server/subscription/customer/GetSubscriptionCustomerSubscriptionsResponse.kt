package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.PageInfo
import io.portone.sdk.server.common.Subscription
import kotlinx.serialization.Serializable

/** 고객의 구독 다건 조회 성공 응답 */
@Serializable
public data class GetSubscriptionCustomerSubscriptionsResponse(
  /** 조회된 구독 리스트 */
  val items: List<Subscription>,
  /** 페이지 정보 */
  val page: PageInfo,
)



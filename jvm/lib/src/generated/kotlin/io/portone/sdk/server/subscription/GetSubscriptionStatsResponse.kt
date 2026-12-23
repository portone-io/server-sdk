package io.portone.sdk.server.subscription

import io.portone.sdk.server.subscription.SubscriptionStatusCount
import kotlinx.serialization.Serializable

/** 구독 집계 조회 성공 응답 */
@Serializable
public data class GetSubscriptionStatsResponse(
  /**
   * 상태별 건수
   *
   * 모든 구독 상태가 하나씩 담깁니다. 해당하는 구독이 없는 상태의 건수는 0입니다.
   */
  val statusCounts: List<SubscriptionStatusCount>,
)



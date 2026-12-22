package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.SubscriptionStatus
import kotlinx.serialization.Serializable

/** 구독 상태별 건수 */
@Serializable
public data class SubscriptionStatusCount(
  /** 구독 상태 */
  val status: SubscriptionStatus,
  /** 건수 */
  val count: Long,
)



package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Subscription
import kotlinx.serialization.Serializable

/** 구독 조회 성공 응답 */
@Serializable
public data class GetSubscriptionResponse(
  /** 조회된 구독 */
  val subscription: Subscription,
)



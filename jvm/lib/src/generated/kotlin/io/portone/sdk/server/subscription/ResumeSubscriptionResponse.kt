package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Subscription
import kotlinx.serialization.Serializable

/** 구독 재개 성공 응답 */
@Serializable
public data class ResumeSubscriptionResponse(
  /** 반영된 구독 */
  val subscription: Subscription,
)



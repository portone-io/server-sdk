package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Subscription
import kotlinx.serialization.Serializable

/** 구독 수정 성공 응답 */
@Serializable
public data class UpdateSubscriptionResponse(
  /** 수정된 구독 */
  val subscription: Subscription,
)



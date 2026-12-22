package io.portone.sdk.server.common

import io.portone.sdk.server.common.SubscriptionDiscountAppliesTo
import io.portone.sdk.server.common.SubscriptionDiscountDuration
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독에 붙일 할인 */
@Serializable
public data class SubscriptionDiscountApplication(
  /** 할인 아이디 */
  val discountId: String,
  /** 적용 범위 */
  val appliesTo: SubscriptionDiscountAppliesTo,
  /** 지속 방식 */
  val duration: SubscriptionDiscountDuration,
)



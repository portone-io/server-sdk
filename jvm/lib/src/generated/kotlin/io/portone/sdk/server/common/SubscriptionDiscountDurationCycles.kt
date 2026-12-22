package io.portone.sdk.server.common

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 지정한 회차만큼 적용 */
@Serializable
@SerialName("CYCLES")
public data class SubscriptionDiscountDurationCycles(
  /** 적용 회차 수 */
  val count: Int,
) : SubscriptionDiscountDuration.Recognized



package io.portone.sdk.server.common

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 한 회차만 적용 */
@Serializable
@SerialName("ONCE")
public data object SubscriptionDiscountDurationOnce : SubscriptionDiscountDuration.Recognized



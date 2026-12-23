package io.portone.sdk.server.common

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 소진 없이 계속 적용 */
@Serializable
@SerialName("FOREVER")
public data object SubscriptionDiscountDurationForever : SubscriptionDiscountDuration.Recognized



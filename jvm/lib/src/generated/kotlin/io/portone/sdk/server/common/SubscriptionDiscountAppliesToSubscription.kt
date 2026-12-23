package io.portone.sdk.server.common

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 인보이스 전체에 적용 */
@Serializable
@SerialName("SUBSCRIPTION")
public data object SubscriptionDiscountAppliesToSubscription : SubscriptionDiscountAppliesTo.Recognized



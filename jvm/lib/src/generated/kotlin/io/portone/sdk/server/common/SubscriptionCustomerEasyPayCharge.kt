package io.portone.sdk.server.common

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 충전식 포인트 */
@Serializable
@SerialName("CHARGE")
public data object SubscriptionCustomerEasyPayCharge : SubscriptionCustomerEasyPayMethod.Recognized



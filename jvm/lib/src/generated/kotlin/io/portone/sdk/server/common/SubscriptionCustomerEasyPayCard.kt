package io.portone.sdk.server.common

import io.portone.sdk.server.common.SubscriptionCustomerCard
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 카드 */
@Serializable
@SerialName("CARD")
public data class SubscriptionCustomerEasyPayCard(
  /** 카드 정보 */
  val card: SubscriptionCustomerCard,
) : SubscriptionCustomerEasyPayMethod.Recognized



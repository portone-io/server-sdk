package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 다른 구독 고객이 이미 사용 중인 빌링키인 경우 */
@Serializable
@SerialName("SUBSCRIPTION_BILLING_KEY_ALREADY_REGISTERED")
internal data class SubscriptionBillingKeyAlreadyRegisteredError(
  override val message: String? = null,
  /** 해당 빌링키를 사용 중인 고객 아이디 */
  val customerId: String,
) : CreateSubscriptionCustomerError.Recognized



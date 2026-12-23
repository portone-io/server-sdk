package io.portone.sdk.server.errors

import io.portone.sdk.server.subscription.customer.SubscriptionCustomerMode
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독 고객 모드와 다른 모드의 빌링키인 경우 */
@Serializable
@SerialName("SUBSCRIPTION_BILLING_KEY_MODE_MISMATCH")
internal data class SubscriptionBillingKeyModeMismatchError(
  override val message: String? = null,
  /** 구독 고객 모드 */
  val customerMode: SubscriptionCustomerMode,
  /** 빌링키 모드 */
  val billingKeyMode: SubscriptionCustomerMode,
) : CreateSubscriptionCustomerError.Recognized



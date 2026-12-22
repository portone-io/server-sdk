package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 해지하려는 빌링키에 예약 결제가 걸려 있는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES")
internal data class SubscriptionBillingKeyHasSchedulesError(
  override val message: String? = null,
) : RevokeSubscriptionCustomerPaymentMethodError.Recognized



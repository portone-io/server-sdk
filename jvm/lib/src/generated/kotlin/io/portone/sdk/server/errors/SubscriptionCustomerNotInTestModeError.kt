package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독 고객이 테스트 고객이 아닌 경우 */
@Serializable
@SerialName("SUBSCRIPTION_CUSTOMER_NOT_IN_TEST_MODE")
internal data class SubscriptionCustomerNotInTestModeError(
  override val message: String? = null,
) : ChargeTestSubscriptionError.Recognized



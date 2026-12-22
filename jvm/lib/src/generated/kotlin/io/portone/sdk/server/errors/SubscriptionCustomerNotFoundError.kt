package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 요청된 구독 고객이 존재하지 않는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_CUSTOMER_NOT_FOUND")
internal data class SubscriptionCustomerNotFoundError(
  override val message: String? = null,
) : CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, GetSubscriptionCustomerError.Recognized, GetSubscriptionCustomerInvoicesError.Recognized, GetSubscriptionCustomerSubscriptionsError.Recognized, RevokeSubscriptionCustomerPaymentMethodError.Recognized, UpdateSubscriptionCustomerError.Recognized



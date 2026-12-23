package io.portone.sdk.server.subscription.customer

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 인보이스가 있는 고객을 삭제하려는 경우
 *
 * 고객 삭제에서만 발생합니다. 고객·구독·빌링키는 그대로입니다.
 */
@Serializable
@SerialName("SUBSCRIPTION_CUSTOMER_HAS_INVOICES")
public data class SubscriptionCustomerBulkFailureCustomerHasInvoices(
  override val message: String? = null,
) : SubscriptionCustomerBulkFailure.Recognized



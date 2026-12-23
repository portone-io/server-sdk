package io.portone.sdk.server.subscription.customer

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 해지하려는 빌링키에 예약 결제가 걸려 있는 경우
 *
 * 고객 삭제에서만 발생합니다. 고객은 삭제되지 않았고, 구독은 이미 해지되었습니다.
 */
@Serializable
@SerialName("SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES")
public data class SubscriptionCustomerBulkFailureBillingKeyHasSchedules(
  override val message: String? = null,
) : SubscriptionCustomerBulkFailure.Recognized



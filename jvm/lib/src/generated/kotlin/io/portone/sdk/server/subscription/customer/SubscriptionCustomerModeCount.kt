package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.subscription.customer.SubscriptionCustomerModeFilter
import kotlinx.serialization.Serializable

/** 결제 구분별 구독 고객 수 */
@Serializable
public data class SubscriptionCustomerModeCount(
  /** 결제 구분 */
  val mode: SubscriptionCustomerModeFilter,
  /** 고객 수 */
  val count: Int,
)



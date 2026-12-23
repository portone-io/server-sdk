package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.SubscriptionCustomer
import io.portone.sdk.server.subscription.customer.SubscriptionCustomerBulkFailure
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 고객 한 건의 처리 결과 */
@Serializable
public data class SubscriptionCustomerBulkItem(
  /** 고객 아이디 */
  val customerId: String,
  /**
   * 반영된 고객
   *
   * 처리한 경우에만 있습니다.
   */
  val customer: SubscriptionCustomer? = null,
  /**
   * 처리하지 못한 사유
   *
   * 처리하지 못한 경우에만 있습니다.
   */
  val failure: SubscriptionCustomerBulkFailure? = null,
)



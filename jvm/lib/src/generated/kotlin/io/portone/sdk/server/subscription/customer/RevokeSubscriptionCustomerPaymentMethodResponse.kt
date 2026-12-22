package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.SubscriptionCustomer
import kotlinx.serialization.Serializable

/** 구독 고객 결제수단 해지 성공 응답 */
@Serializable
public data class RevokeSubscriptionCustomerPaymentMethodResponse(
  /** 반영된 고객 */
  val customer: SubscriptionCustomer,
)



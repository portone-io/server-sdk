package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.subscription.customer.SubscriptionCustomerBulkItem
import kotlinx.serialization.Serializable

/** 구독 고객 일괄 휴면 전환 성공 응답 */
@Serializable
public data class MarkSubscriptionCustomersDormantResponse(
  /**
   * 건별 결과
   *
   * 요청한 순서대로입니다.
   */
  val items: List<SubscriptionCustomerBulkItem>,
)



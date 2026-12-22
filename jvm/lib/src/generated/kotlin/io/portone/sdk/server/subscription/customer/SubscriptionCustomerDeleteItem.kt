package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.serializers.InstantSerializer
import io.portone.sdk.server.subscription.customer.SubscriptionCustomerBulkFailure
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 고객 한 건의 삭제 결과 */
@Serializable
public data class SubscriptionCustomerDeleteItem(
  /** 고객 아이디 */
  val customerId: String,
  /**
   * 삭제 시각
   *
   * 삭제한 경우에만 있습니다. 이미 삭제된 고객이면 처음 삭제한 시각입니다.
   */
  val deletedAt: @Serializable(InstantSerializer::class) Instant? = null,
  /**
   * 삭제하지 못한 사유
   *
   * 삭제하지 못한 경우에만 있습니다.
   */
  val failure: SubscriptionCustomerBulkFailure? = null,
)



package io.portone.sdk.server.subscription.customer

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 빌링키 해지가 실패한 경우
 *
 * 고객 삭제에서만 발생합니다. 고객은 삭제되지 않았고, 구독은 이미 해지되었습니다.
 */
@Serializable
@SerialName("SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED")
public data class SubscriptionCustomerBulkFailureBillingKeyRevokeFailed(
  override val message: String? = null,
  /** 결제사 오류 코드 */
  val pgCode: String? = null,
  /** 결제사 오류 메시지 */
  val pgMessage: String? = null,
) : SubscriptionCustomerBulkFailure.Recognized



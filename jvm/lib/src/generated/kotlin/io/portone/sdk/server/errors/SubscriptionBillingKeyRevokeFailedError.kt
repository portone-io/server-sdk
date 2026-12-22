package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 빌링키 해지가 실패한 경우 */
@Serializable
@SerialName("SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED")
internal data class SubscriptionBillingKeyRevokeFailedError(
  override val message: String? = null,
  /** 결제사 오류 코드 */
  val pgCode: String? = null,
  /** 결제사 오류 메시지 */
  val pgMessage: String? = null,
) : RevokeSubscriptionCustomerPaymentMethodError.Recognized



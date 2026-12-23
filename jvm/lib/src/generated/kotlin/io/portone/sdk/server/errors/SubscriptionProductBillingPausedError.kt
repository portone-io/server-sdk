package io.portone.sdk.server.errors

import kotlin.Array
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독 상품의 청구가 중지된 경우 */
@Serializable
@SerialName("SUBSCRIPTION_PRODUCT_BILLING_PAUSED")
internal data class SubscriptionProductBillingPausedError(
  override val message: String? = null,
  /** 청구가 중지된 상품 아이디 */
  val productIds: List<String>,
) : ChargeTestSubscriptionError.Recognized, CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, CreateSubscriptionInvoiceError.Recognized, PreRegisterSubscriptionError.Recognized, UpdateSubscriptionError.Recognized



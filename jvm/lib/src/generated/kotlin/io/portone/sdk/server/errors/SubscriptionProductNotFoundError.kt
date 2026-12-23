package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 요청된 구독 상품이 존재하지 않는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_PRODUCT_NOT_FOUND")
internal data class SubscriptionProductNotFoundError(
  override val message: String? = null,
) : ArchiveSubscriptionProductError.Recognized, CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, CreateSubscriptionInvoiceError.Recognized, GetSubscriptionProductError.Recognized, PauseSubscriptionProductBillingError.Recognized, PreRegisterSubscriptionError.Recognized, ResumeSubscriptionProductBillingError.Recognized, UnarchiveSubscriptionProductError.Recognized, UpdateSubscriptionError.Recognized, UpdateSubscriptionProductError.Recognized



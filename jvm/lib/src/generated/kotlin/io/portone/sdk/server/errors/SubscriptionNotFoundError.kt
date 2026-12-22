package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 요청된 구독이 존재하지 않는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_NOT_FOUND")
internal data class SubscriptionNotFoundError(
  override val message: String? = null,
) : AddSubscriptionDiscountError.Recognized, CancelSubscriptionError.Recognized, ChargeTestSubscriptionError.Recognized, CreateSubscriptionInvoiceError.Recognized, GetSubscriptionDiscountUsagesError.Recognized, GetSubscriptionError.Recognized, GetSubscriptionInvoicesError.Recognized, PauseSubscriptionError.Recognized, PreviewSubscriptionInvoiceError.Recognized, RemoveSubscriptionDiscountError.Recognized, ResumeSubscriptionError.Recognized, UpdateSubscriptionError.Recognized



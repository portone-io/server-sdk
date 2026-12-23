package io.portone.sdk.server.errors

import io.portone.sdk.server.common.SubscriptionStatus
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 현재 구독 상태에서 허용되지 않는 요청인 경우 */
@Serializable
@SerialName("SUBSCRIPTION_STATUS_NOT_ALLOWED")
internal data class SubscriptionStatusNotAllowedError(
  override val message: String? = null,
  /** 현재 구독 상태 */
  val status: SubscriptionStatus,
) : AddSubscriptionDiscountError.Recognized, ChargeTestSubscriptionError.Recognized, CreateSubscriptionInvoiceError.Recognized, PauseSubscriptionError.Recognized, PreviewSubscriptionInvoiceError.Recognized, RegenerateSubscriptionInvoiceError.Recognized, RemoveSubscriptionDiscountError.Recognized, ResumeSubscriptionError.Recognized, UpdateSubscriptionError.Recognized



package io.portone.sdk.server.errors

import io.portone.sdk.server.common.SubscriptionInvoiceStatus
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 현재 인보이스 상태에서 허용되지 않는 요청인 경우 */
@Serializable
@SerialName("SUBSCRIPTION_INVOICE_STATUS_NOT_ALLOWED")
internal data class SubscriptionInvoiceStatusNotAllowedError(
  override val message: String? = null,
  /** 현재 인보이스 상태 */
  val status: SubscriptionInvoiceStatus,
) : CancelSubscriptionInvoiceError.Recognized, RegenerateSubscriptionInvoiceError.Recognized, RetrySubscriptionInvoiceError.Recognized, SettleSubscriptionInvoiceError.Recognized



package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 이미 재생성된 구독 인보이스인 경우 */
@Serializable
@SerialName("SUBSCRIPTION_INVOICE_ALREADY_REGENERATED")
internal data class SubscriptionInvoiceAlreadyRegeneratedError(
  override val message: String? = null,
) : RegenerateSubscriptionInvoiceError.Recognized



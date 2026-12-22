package io.portone.sdk.server.subscription.invoice

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 0원 완납
 *
 * 청구 금액이 0원이라 결제 없이 완납했습니다.
 */
@Serializable
@SerialName("ZERO_AMOUNT_PAID")
public data object SubscriptionInvoiceEventZeroAmountPaid : SubscriptionInvoiceEventDetail.Recognized



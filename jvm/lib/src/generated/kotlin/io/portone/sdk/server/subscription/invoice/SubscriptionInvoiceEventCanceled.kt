package io.portone.sdk.server.subscription.invoice

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 청구 취소 */
@Serializable
@SerialName("CANCELED")
public data object SubscriptionInvoiceEventCanceled : SubscriptionInvoiceEventDetail.Recognized



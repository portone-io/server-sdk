package io.portone.sdk.server.subscription.invoiceemailtemplate

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 포트원 이메일
 *
 * 포트원 주소(no-reply@portone.io)로 보냅니다.
 */
@Serializable
@SerialName("PORTONE")
public data object SubscriptionInvoiceEmailFromEmailPortone : SubscriptionInvoiceEmailFromEmail.Recognized



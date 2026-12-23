package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 요청된 인보이스 메일 템플릿이 존재하지 않는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NOT_FOUND")
internal data class SubscriptionInvoiceEmailTemplateNotFoundError(
  override val message: String? = null,
) : ActivateSubscriptionInvoiceEmailTemplateError.Recognized, DeactivateSubscriptionInvoiceEmailTemplateError.Recognized, DeleteSubscriptionInvoiceEmailTemplateError.Recognized, GetSubscriptionInvoiceEmailTemplateError.Recognized, UpdateSubscriptionInvoiceEmailTemplateError.Recognized



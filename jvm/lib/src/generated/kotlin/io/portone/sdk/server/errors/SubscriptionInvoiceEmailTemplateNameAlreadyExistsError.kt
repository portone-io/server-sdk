package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 상점에 같은 이름의 인보이스 메일 템플릿이 이미 있는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NAME_ALREADY_EXISTS")
internal data class SubscriptionInvoiceEmailTemplateNameAlreadyExistsError(
  override val message: String? = null,
) : CreateSubscriptionInvoiceEmailTemplateError.Recognized, UpdateSubscriptionInvoiceEmailTemplateError.Recognized



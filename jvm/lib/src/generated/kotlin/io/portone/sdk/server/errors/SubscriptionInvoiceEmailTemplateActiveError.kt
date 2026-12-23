package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 활성 인보이스 메일 템플릿이라 삭제할 수 없는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_ACTIVE")
internal data class SubscriptionInvoiceEmailTemplateActiveError(
  override val message: String? = null,
) : DeleteSubscriptionInvoiceEmailTemplateError.Recognized



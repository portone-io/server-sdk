package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 인증된 발신 도메인이 없어 우리 회사 이메일로 보내는 인보이스 메일 템플릿을 활성 상태로 둘 수 없는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_INVOICE_EMAIL_SENDER_DOMAIN_NOT_VERIFIED")
internal data class SubscriptionInvoiceEmailSenderDomainNotVerifiedError(
  override val message: String? = null,
) : ActivateSubscriptionInvoiceEmailTemplateError.Recognized, UpdateSubscriptionInvoiceEmailTemplateError.Recognized



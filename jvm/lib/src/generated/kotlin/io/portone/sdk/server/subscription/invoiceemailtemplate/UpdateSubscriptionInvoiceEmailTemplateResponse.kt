package io.portone.sdk.server.subscription.invoiceemailtemplate

import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailTemplate
import kotlinx.serialization.Serializable

/** 인보이스 메일 템플릿 수정 성공 응답 */
@Serializable
public data class UpdateSubscriptionInvoiceEmailTemplateResponse(
  /** 수정된 인보이스 메일 템플릿 */
  val invoiceEmailTemplate: SubscriptionInvoiceEmailTemplate,
)



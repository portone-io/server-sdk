package io.portone.sdk.server.subscription.invoiceemailtemplate

import kotlin.String
import kotlinx.serialization.Serializable

/** 인보이스 메일 템플릿 삭제 성공 응답 */
@Serializable
public data class DeleteSubscriptionInvoiceEmailTemplateResponse(
  /** 삭제된 인보이스 메일 템플릿 아이디 */
  val invoiceEmailTemplateId: String,
)



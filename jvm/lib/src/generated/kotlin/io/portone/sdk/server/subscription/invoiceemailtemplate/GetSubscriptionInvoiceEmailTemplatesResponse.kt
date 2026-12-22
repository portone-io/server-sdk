package io.portone.sdk.server.subscription.invoiceemailtemplate

import io.portone.sdk.server.common.PageInfo
import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailTemplate
import kotlinx.serialization.Serializable

/** 인보이스 메일 템플릿 다건 조회 성공 응답 */
@Serializable
public data class GetSubscriptionInvoiceEmailTemplatesResponse(
  /** 조회된 인보이스 메일 템플릿 리스트 */
  val items: List<SubscriptionInvoiceEmailTemplate>,
  /** 페이지 정보 */
  val page: PageInfo,
)



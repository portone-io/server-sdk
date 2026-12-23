package io.portone.sdk.server.subscription.invoiceemailtemplate

import io.portone.sdk.server.subscription.invoiceemailtemplate.UpdateSubscriptionInvoiceEmailTemplateBodySender
import kotlinx.serialization.Serializable

/**
 * 메일 언어별 발신자 정보 수정 입력
 *
 * 언어마다 입력한 필드만 고칩니다. 정보가 없던 언어는 입력한 값으로 새로 만듭니다.
 */
@Serializable
public data class UpdateSubscriptionInvoiceEmailTemplateBodySenders(
  /**
   * 한국어
   *
   * null로 지울 수 없습니다. 상호(companyName)는 필수입니다.
   */
  val koKr: UpdateSubscriptionInvoiceEmailTemplateBodySender? = null,
  /**
   * 영어
   *
   * null을 보내면 지웁니다.
   */
  val enUs: UpdateSubscriptionInvoiceEmailTemplateBodySender? = null,
  /**
   * 일본어
   *
   * null을 보내면 지웁니다.
   */
  val jaJp: UpdateSubscriptionInvoiceEmailTemplateBodySender? = null,
)



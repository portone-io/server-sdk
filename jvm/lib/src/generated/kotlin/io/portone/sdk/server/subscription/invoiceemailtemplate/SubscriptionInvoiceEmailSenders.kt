package io.portone.sdk.server.subscription.invoiceemailtemplate

import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailSender
import kotlinx.serialization.Serializable

/**
 * 메일 언어별 발신자 정보
 *
 * 영어·일본어 정보가 없거나 필드가 비어 있으면 한국어 값을 씁니다.
 */
@Serializable
public data class SubscriptionInvoiceEmailSenders(
  /**
   * 한국어
   *
   * 상호(companyName)는 필수입니다. 나머지 필드는 선택입니다.
   */
  val koKr: SubscriptionInvoiceEmailSender,
  /** 영어 */
  val enUs: SubscriptionInvoiceEmailSender? = null,
  /** 일본어 */
  val jaJp: SubscriptionInvoiceEmailSender? = null,
)



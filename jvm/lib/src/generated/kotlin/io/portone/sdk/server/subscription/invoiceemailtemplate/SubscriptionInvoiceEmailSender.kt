package io.portone.sdk.server.subscription.invoiceemailtemplate

import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 인보이스 메일 발신자 정보
 *
 * 메일 본문 하단에 표시됩니다. 이메일은 회신 주소로도 씁니다.
 */
@Serializable
public data class SubscriptionInvoiceEmailSender(
  /** 상호 */
  val companyName: String? = null,
  /** 사업자등록번호 */
  val businessRegistrationNumber: String? = null,
  /** 주소 */
  val address: String? = null,
  /** 이메일 */
  val email: String? = null,
  /** 웹사이트 주소 */
  val websiteUrl: String? = null,
  /** 전화번호 */
  val phoneNumber: String? = null,
)



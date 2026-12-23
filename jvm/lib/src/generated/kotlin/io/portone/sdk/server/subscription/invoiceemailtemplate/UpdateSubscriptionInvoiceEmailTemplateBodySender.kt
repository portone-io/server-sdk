package io.portone.sdk.server.subscription.invoiceemailtemplate

import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 인보이스 메일 발신자 정보 수정 입력
 *
 * 입력한 필드만 고칩니다. null을 보내면 그 필드를 지웁니다.
 */
@Serializable
public data class UpdateSubscriptionInvoiceEmailTemplateBodySender(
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



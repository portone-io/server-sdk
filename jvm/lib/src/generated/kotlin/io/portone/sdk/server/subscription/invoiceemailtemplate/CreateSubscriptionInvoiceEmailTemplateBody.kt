package io.portone.sdk.server.subscription.invoiceemailtemplate

import io.portone.sdk.server.common.SubscriptionInvoiceEmailEventType
import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailFromEmail
import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailSenders
import kotlin.String
import kotlinx.serialization.Serializable

/** 인보이스 메일 템플릿 생성 입력 정보 */
@Serializable
internal data class CreateSubscriptionInvoiceEmailTemplateBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 템플릿 이름 */
  val name: String,
  /**
   * 로고 이미지 주소
   *
   * 메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다.
   */
  val logoImageUrl: String? = null,
  /** 발신자 정보 */
  val senders: SubscriptionInvoiceEmailSenders,
  /** 발신 이메일 */
  val fromEmail: SubscriptionInvoiceEmailFromEmail,
  /** 보낼 메일 유형 */
  val events: List<SubscriptionInvoiceEmailEventType>,
)



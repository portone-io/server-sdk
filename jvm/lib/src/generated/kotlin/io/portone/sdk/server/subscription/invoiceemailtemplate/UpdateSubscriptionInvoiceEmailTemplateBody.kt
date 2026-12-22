package io.portone.sdk.server.subscription.invoiceemailtemplate

import io.portone.sdk.server.common.SubscriptionInvoiceEmailEventType
import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailFromEmail
import io.portone.sdk.server.subscription.invoiceemailtemplate.UpdateSubscriptionInvoiceEmailTemplateBodySenders
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 인보이스 메일 템플릿 수정 입력 정보
 *
 * 입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
 */
@Serializable
internal data class UpdateSubscriptionInvoiceEmailTemplateBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 템플릿 이름 */
  val name: String? = null,
  /**
   * 로고 이미지 주소
   *
   * 메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다. null을 보내면 지웁니다.
   */
  val logoImageUrl: String? = null,
  /** 발신자 정보 */
  val senders: UpdateSubscriptionInvoiceEmailTemplateBodySenders? = null,
  /**
   * 발신 이메일
   *
   * 입력한 값으로 교체합니다.
   */
  val fromEmail: SubscriptionInvoiceEmailFromEmail? = null,
  /**
   * 보낼 메일 유형
   *
   * 입력한 값으로 전체를 교체합니다.
   */
  val events: List<SubscriptionInvoiceEmailEventType>? = null,
)



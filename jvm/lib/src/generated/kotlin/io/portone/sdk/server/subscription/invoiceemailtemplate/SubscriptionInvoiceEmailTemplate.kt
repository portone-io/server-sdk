package io.portone.sdk.server.subscription.invoiceemailtemplate

import io.portone.sdk.server.common.SubscriptionInvoiceEmailEventType
import io.portone.sdk.server.serializers.InstantSerializer
import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailFromEmail
import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailSenders
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 인보이스 메일 템플릿
 *
 * 상점에 여러 개 둘 수 있고 활성 템플릿은 상점당 하나입니다. 활성 템플릿이 없으면 인보이스 메일을 보내지 않습니다.
 */
@Serializable
public data class SubscriptionInvoiceEmailTemplate(
  /** 템플릿 아이디 */
  val id: String,
  /** 템플릿 이름 */
  val name: String,
  /**
   * 로고 이미지 주소
   *
   * 메일 상단에 표시하는 로고 이미지 주소입니다.
   */
  val logoImageUrl: String? = null,
  /** 발신자 정보 */
  val senders: SubscriptionInvoiceEmailSenders,
  /** 발신 이메일 */
  val fromEmail: SubscriptionInvoiceEmailFromEmail,
  /** 보낼 메일 유형 */
  val events: List<SubscriptionInvoiceEmailEventType>,
  /** 활성 여부 */
  val isActive: Boolean,
  /** 생성 시각 */
  val createdAt: @Serializable(InstantSerializer::class) Instant,
  /** 수정 시각 */
  val updatedAt: @Serializable(InstantSerializer::class) Instant,
)



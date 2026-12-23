package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoiceEmailEventType
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 인보이스 메일 발송
 *
 * 처리내역 시각은 보낸 시각입니다.
 */
@Serializable
@SerialName("INVOICE_EMAIL_SENT")
public data class SubscriptionInvoiceEventInvoiceEmailSent(
  /** 메일 유형 */
  val emailType: SubscriptionInvoiceEmailEventType,
  /**
   * 받는 이메일 주소
   *
   * 보낸 뒤 고객 정보가 바뀌어도 보낸 때의 주소입니다.
   */
  val toAddress: String,
) : SubscriptionInvoiceEventDetail.Recognized



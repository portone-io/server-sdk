package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoiceEmailEventType
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceEmailFailureReason
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 인보이스 메일 발송 실패
 *
 * 여러 번 다시 시도했지만 보내지 못했습니다. 처리내역 시각은 발송을 멈춘 시각입니다.
 */
@Serializable
@SerialName("INVOICE_EMAIL_FAILED")
public data class SubscriptionInvoiceEventInvoiceEmailFailed(
  /** 메일 유형 */
  val emailType: SubscriptionInvoiceEmailEventType,
  /** 받는 이메일 주소 */
  val toAddress: String,
  /** 실패 사유 */
  val reason: SubscriptionInvoiceEmailFailureReason,
) : SubscriptionInvoiceEventDetail.Recognized



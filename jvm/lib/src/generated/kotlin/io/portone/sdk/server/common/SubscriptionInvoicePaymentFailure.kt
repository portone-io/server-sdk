package io.portone.sdk.server.common

import io.portone.sdk.server.common.SubscriptionInvoicePaymentFailureReason
import io.portone.sdk.server.common.SubscriptionInvoicePaymentFailureType
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 인보이스 결제 실패 정보 */
@Serializable
public data class SubscriptionInvoicePaymentFailure(
  /** 실패 유형 */
  val type: SubscriptionInvoicePaymentFailureType,
  /**
   * 결제사 오류 코드
   *
   * 결제사가 거절한 경우에만 존재합니다.
   */
  val pgCode: String? = null,
  /**
   * 결제사 오류 메시지
   *
   * 결제사가 거절한 경우에만 존재합니다.
   */
  val pgMessage: String? = null,
  /**
   * 실패 사유
   *
   * 결제 요청이 검증에서 거절되는 등 사유 문장이 있는 경우에만 존재합니다.
   */
  val message: String? = null,
  /**
   * 실패 사유 분류
   *
   * 결제사가 거절한 경우에만 존재합니다.
   */
  val reason: SubscriptionInvoicePaymentFailureReason? = null,
)



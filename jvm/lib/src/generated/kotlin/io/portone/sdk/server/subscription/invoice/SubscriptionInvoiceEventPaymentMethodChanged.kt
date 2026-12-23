package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoiceMethod
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 결제 수단 변경
 *
 * 실패한 채로 있는 동안 고객 빌링키가 바뀌었습니다. 다음 재시도는 이 수단으로 나갑니다.
 */
@Serializable
@SerialName("PAYMENT_METHOD_CHANGED")
public data class SubscriptionInvoiceEventPaymentMethodChanged(
  /** 바뀐 결제 수단 */
  val method: SubscriptionInvoiceMethod,
) : SubscriptionInvoiceEventDetail.Recognized



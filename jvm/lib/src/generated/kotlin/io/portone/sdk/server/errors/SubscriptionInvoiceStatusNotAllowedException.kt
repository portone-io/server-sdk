package io.portone.sdk.server.errors

import io.portone.sdk.server.common.SubscriptionInvoiceStatus
import io.portone.sdk.server.errors.SubscriptionInvoiceStatusNotAllowedError
import java.lang.Exception


/** 현재 인보이스 상태에서 허용되지 않는 요청인 경우 */
public class SubscriptionInvoiceStatusNotAllowedException internal constructor(
  cause: SubscriptionInvoiceStatusNotAllowedError
) : PortOneException(cause.message), CancelSubscriptionInvoiceException, RegenerateSubscriptionInvoiceException, RetrySubscriptionInvoiceException, SettleSubscriptionInvoiceException {
  /** 현재 인보이스 상태 */
  public val status: SubscriptionInvoiceStatus = cause.status
}

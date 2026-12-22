package io.portone.sdk.server.errors

import io.portone.sdk.server.common.SubscriptionStatus
import io.portone.sdk.server.errors.SubscriptionStatusNotAllowedError
import java.lang.Exception


/** 현재 구독 상태에서 허용되지 않는 요청인 경우 */
public class SubscriptionStatusNotAllowedException internal constructor(
  cause: SubscriptionStatusNotAllowedError
) : PortOneException(cause.message), AddSubscriptionDiscountException, ChargeTestSubscriptionException, CreateSubscriptionInvoiceException, PauseSubscriptionException, PreviewSubscriptionInvoiceException, RegenerateSubscriptionInvoiceException, RemoveSubscriptionDiscountException, ResumeSubscriptionException, UpdateSubscriptionException {
  /** 현재 구독 상태 */
  public val status: SubscriptionStatus = cause.status
}

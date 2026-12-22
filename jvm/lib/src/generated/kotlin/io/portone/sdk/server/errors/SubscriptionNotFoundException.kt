package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionNotFoundError
import java.lang.Exception


/** 요청된 구독이 존재하지 않는 경우 */
public class SubscriptionNotFoundException internal constructor(
  cause: SubscriptionNotFoundError
) : PortOneException(cause.message), AddSubscriptionDiscountException, CancelSubscriptionException, ChargeTestSubscriptionException, CreateSubscriptionInvoiceException, GetSubscriptionDiscountUsagesException, GetSubscriptionException, GetSubscriptionInvoicesException, PauseSubscriptionException, PreviewSubscriptionInvoiceException, RemoveSubscriptionDiscountException, ResumeSubscriptionException, UpdateSubscriptionException {
}

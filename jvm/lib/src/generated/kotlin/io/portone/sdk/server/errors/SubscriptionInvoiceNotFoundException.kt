package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionInvoiceNotFoundError
import java.lang.Exception


/** 요청된 구독 인보이스가 존재하지 않는 경우 */
public class SubscriptionInvoiceNotFoundException internal constructor(
  cause: SubscriptionInvoiceNotFoundError
) : PortOneException(cause.message), CancelSubscriptionInvoiceException, GetSubscriptionInvoiceException, RegenerateSubscriptionInvoiceException, RetrySubscriptionInvoiceException, SettleSubscriptionInvoiceException {
}

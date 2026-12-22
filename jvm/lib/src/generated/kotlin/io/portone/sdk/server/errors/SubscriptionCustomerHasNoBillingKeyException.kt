package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionCustomerHasNoBillingKeyError
import java.lang.Exception


/** 구독 고객에게 사용 가능한 빌링키가 없는 경우 */
public class SubscriptionCustomerHasNoBillingKeyException internal constructor(
  cause: SubscriptionCustomerHasNoBillingKeyError
) : PortOneException(cause.message), ChargeTestSubscriptionException, CreateSubscriptionCustomerException, CreateSubscriptionException, CreateSubscriptionInvoiceException, RegenerateSubscriptionInvoiceException, RetrySubscriptionInvoiceException {
}

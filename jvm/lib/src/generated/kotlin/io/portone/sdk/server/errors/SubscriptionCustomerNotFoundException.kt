package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionCustomerNotFoundError
import java.lang.Exception


/** 요청된 구독 고객이 존재하지 않는 경우 */
public class SubscriptionCustomerNotFoundException internal constructor(
  cause: SubscriptionCustomerNotFoundError
) : PortOneException(cause.message), CreateSubscriptionCustomerException, CreateSubscriptionException, GetSubscriptionCustomerException, GetSubscriptionCustomerInvoicesException, GetSubscriptionCustomerSubscriptionsException, RevokeSubscriptionCustomerPaymentMethodException, UpdateSubscriptionCustomerException {
}

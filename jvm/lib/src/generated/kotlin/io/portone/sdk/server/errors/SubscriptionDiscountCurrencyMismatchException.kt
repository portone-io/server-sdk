package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionDiscountCurrencyMismatchError
import java.lang.Exception


/** 구독 할인의 통화가 구독의 통화와 다른 경우 */
public class SubscriptionDiscountCurrencyMismatchException internal constructor(
  cause: SubscriptionDiscountCurrencyMismatchError
) : PortOneException(cause.message), AddSubscriptionDiscountException, CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException {
}

package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionDiscountAlreadyAppliedError
import java.lang.Exception


/** 같은 구독 할인이 이미 붙어 있는 경우 */
public class SubscriptionDiscountAlreadyAppliedException internal constructor(
  cause: SubscriptionDiscountAlreadyAppliedError
) : PortOneException(cause.message), AddSubscriptionDiscountException, CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException {
}

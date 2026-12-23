package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionCurrencyMismatchError
import java.lang.Exception


/** 담긴 상품들의 통화가 서로 다르거나, 시작한 구독의 통화 또는 붙어 있는 정액 할인의 통화와 다른 경우 */
public class SubscriptionCurrencyMismatchException internal constructor(
  cause: SubscriptionCurrencyMismatchError
) : PortOneException(cause.message), CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException, UpdateSubscriptionException {
}

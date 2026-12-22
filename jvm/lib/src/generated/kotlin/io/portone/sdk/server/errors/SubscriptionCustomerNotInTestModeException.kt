package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionCustomerNotInTestModeError
import java.lang.Exception


/** 구독 고객이 테스트 고객이 아닌 경우 */
public class SubscriptionCustomerNotInTestModeException internal constructor(
  cause: SubscriptionCustomerNotInTestModeError
) : PortOneException(cause.message), ChargeTestSubscriptionException {
}

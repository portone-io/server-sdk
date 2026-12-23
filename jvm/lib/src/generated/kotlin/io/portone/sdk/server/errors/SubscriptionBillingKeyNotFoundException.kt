package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionBillingKeyNotFoundError
import java.lang.Exception


/** 구독에 사용할 수 있는 빌링키가 아닌 경우 */
public class SubscriptionBillingKeyNotFoundException internal constructor(
  cause: SubscriptionBillingKeyNotFoundError
) : PortOneException(cause.message), CreateSubscriptionCustomerException {
}

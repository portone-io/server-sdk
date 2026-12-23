package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionBillingKeyAlreadyRegisteredError
import java.lang.Exception
import kotlin.String


/** 다른 구독 고객이 이미 사용 중인 빌링키인 경우 */
public class SubscriptionBillingKeyAlreadyRegisteredException internal constructor(
  cause: SubscriptionBillingKeyAlreadyRegisteredError
) : PortOneException(cause.message), CreateSubscriptionCustomerException {
  public val customerId: String = cause.customerId
}

package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionBillingKeyModeMismatchError
import io.portone.sdk.server.subscription.customer.SubscriptionCustomerMode
import java.lang.Exception


/** 구독 고객 모드와 다른 모드의 빌링키인 경우 */
public class SubscriptionBillingKeyModeMismatchException internal constructor(
  cause: SubscriptionBillingKeyModeMismatchError
) : PortOneException(cause.message), CreateSubscriptionCustomerException {
  /** 구독 고객 모드 */
  public val customerMode: SubscriptionCustomerMode = cause.customerMode
  /** 빌링키 모드 */
  public val billingKeyMode: SubscriptionCustomerMode = cause.billingKeyMode
}

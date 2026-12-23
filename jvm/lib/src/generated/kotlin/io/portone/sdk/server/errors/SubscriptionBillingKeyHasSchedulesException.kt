package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionBillingKeyHasSchedulesError
import java.lang.Exception


/** 해지하려는 빌링키에 예약 결제가 걸려 있는 경우 */
public class SubscriptionBillingKeyHasSchedulesException internal constructor(
  cause: SubscriptionBillingKeyHasSchedulesError
) : PortOneException(cause.message), RevokeSubscriptionCustomerPaymentMethodException {
}

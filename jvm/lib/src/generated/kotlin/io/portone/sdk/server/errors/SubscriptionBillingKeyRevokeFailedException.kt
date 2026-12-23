package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionBillingKeyRevokeFailedError
import java.lang.Exception
import kotlin.String


/** 빌링키 해지가 실패한 경우 */
public class SubscriptionBillingKeyRevokeFailedException internal constructor(
  cause: SubscriptionBillingKeyRevokeFailedError
) : PortOneException(cause.message), RevokeSubscriptionCustomerPaymentMethodException {
  public val pgCode: String? = cause.pgCode
  public val pgMessage: String? = cause.pgMessage
}

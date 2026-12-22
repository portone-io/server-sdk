package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionProductBillingPausedError
import java.lang.Exception
import kotlin.Array
import kotlin.String


/** 구독 상품의 청구가 중지된 경우 */
public class SubscriptionProductBillingPausedException internal constructor(
  cause: SubscriptionProductBillingPausedError
) : PortOneException(cause.message), ChargeTestSubscriptionException, CreateSubscriptionCustomerException, CreateSubscriptionException, CreateSubscriptionInvoiceException, PreRegisterSubscriptionException, UpdateSubscriptionException {
  /** 청구가 중지된 상품 아이디 */
  public val productIds: List<String> = cause.productIds
}

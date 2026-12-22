package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionDiscountRedeemByPassedError
import java.lang.Exception


/** 구독 할인의 적용 마감일이 지난 경우 */
public class SubscriptionDiscountRedeemByPassedException internal constructor(
  cause: SubscriptionDiscountRedeemByPassedError
) : PortOneException(cause.message), AddSubscriptionDiscountException, CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException {
}

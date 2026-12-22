package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionDiscountArchivedError
import java.lang.Exception


/** 구독 할인이 보관된 경우 */
public class SubscriptionDiscountArchivedException internal constructor(
  cause: SubscriptionDiscountArchivedError
) : PortOneException(cause.message), AddSubscriptionDiscountException, CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException {
}

package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionDiscountNotFoundError
import java.lang.Exception


/** 요청된 구독 할인이 존재하지 않는 경우 */
public class SubscriptionDiscountNotFoundException internal constructor(
  cause: SubscriptionDiscountNotFoundError
) : PortOneException(cause.message), AddSubscriptionDiscountException, ArchiveSubscriptionDiscountException, CreateSubscriptionCustomerException, CreateSubscriptionException, GetSubscriptionDiscountException, PreRegisterSubscriptionException, UnarchiveSubscriptionDiscountException, UpdateSubscriptionDiscountException {
}

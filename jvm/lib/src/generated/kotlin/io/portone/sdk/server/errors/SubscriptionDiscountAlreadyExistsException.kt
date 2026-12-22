package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionDiscountAlreadyExistsError
import java.lang.Exception


/** 같은 아이디의 구독 할인이 이미 존재하는 경우 */
public class SubscriptionDiscountAlreadyExistsException internal constructor(
  cause: SubscriptionDiscountAlreadyExistsError
) : PortOneException(cause.message), CreateSubscriptionDiscountException {
}

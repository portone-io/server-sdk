package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionProductAlreadyExistsError
import java.lang.Exception


/** 같은 아이디의 구독 상품이 이미 존재하는 경우 */
public class SubscriptionProductAlreadyExistsException internal constructor(
  cause: SubscriptionProductAlreadyExistsError
) : PortOneException(cause.message), CreateSubscriptionProductException {
}

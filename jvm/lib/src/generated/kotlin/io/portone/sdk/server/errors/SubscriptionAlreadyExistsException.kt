package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionAlreadyExistsError
import java.lang.Exception


/** 같은 아이디의 구독이 이미 존재하는 경우 */
public class SubscriptionAlreadyExistsException internal constructor(
  cause: SubscriptionAlreadyExistsError
) : PortOneException(cause.message), CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException {
}

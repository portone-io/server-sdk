package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionCustomerEmailRequiredError
import java.lang.Exception


/** 인보이스 메일을 보내려는데 구독 고객의 이메일이 없는 경우 */
public class SubscriptionCustomerEmailRequiredException internal constructor(
  cause: SubscriptionCustomerEmailRequiredError
) : PortOneException(cause.message), CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException, UpdateSubscriptionCustomerException, UpdateSubscriptionException {
}

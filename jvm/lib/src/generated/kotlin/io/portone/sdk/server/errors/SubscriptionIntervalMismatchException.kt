package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionIntervalMismatchError
import java.lang.Exception


/** 담긴 정기 상품들의 청구 주기가 서로 다르거나, 시작한 구독의 청구 주기와 다른 경우 */
public class SubscriptionIntervalMismatchException internal constructor(
  cause: SubscriptionIntervalMismatchError
) : PortOneException(cause.message), CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException, UpdateSubscriptionException {
}

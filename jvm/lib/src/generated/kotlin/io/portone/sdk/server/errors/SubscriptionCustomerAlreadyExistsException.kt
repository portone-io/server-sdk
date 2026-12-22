package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionCustomerAlreadyExistsError
import java.lang.Exception


/**
 * 같은 아이디의 구독 고객이 이미 존재하는 경우
 *
 * 삭제된 고객의 아이디도 다시 쓸 수 없습니다.
 */
public class SubscriptionCustomerAlreadyExistsException internal constructor(
  cause: SubscriptionCustomerAlreadyExistsError
) : PortOneException(cause.message), CreateSubscriptionCustomerException {
}

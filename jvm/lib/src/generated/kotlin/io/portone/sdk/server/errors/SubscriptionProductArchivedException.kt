package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionProductArchivedError
import java.lang.Exception


/** 구독 상품이 보관되어 수정할 수 없는 경우 */
public class SubscriptionProductArchivedException internal constructor(
  cause: SubscriptionProductArchivedError
) : PortOneException(cause.message), CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException, UpdateSubscriptionException, UpdateSubscriptionProductException {
}

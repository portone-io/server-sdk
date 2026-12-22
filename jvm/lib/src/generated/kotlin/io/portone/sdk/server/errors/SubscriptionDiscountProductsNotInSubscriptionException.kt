package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionDiscountProductsNotInSubscriptionError
import java.lang.Exception
import kotlin.Array
import kotlin.String


/** 구독 할인의 적용 대상 상품이 구독에 담겨 있지 않은 경우 */
public class SubscriptionDiscountProductsNotInSubscriptionException internal constructor(
  cause: SubscriptionDiscountProductsNotInSubscriptionError
) : PortOneException(cause.message), AddSubscriptionDiscountException, CreateSubscriptionCustomerException, CreateSubscriptionException, PreRegisterSubscriptionException {
  /** 구독에 담겨 있지 않은 상품 아이디 */
  public val productIds: List<String> = cause.productIds
}

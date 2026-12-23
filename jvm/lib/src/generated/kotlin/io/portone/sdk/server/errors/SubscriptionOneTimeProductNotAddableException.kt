package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionOneTimeProductNotAddableError
import java.lang.Exception
import kotlin.Array
import kotlin.String


/** 첫 회차를 청구한 구독에 일회성 상품을 추가하려는 경우 */
public class SubscriptionOneTimeProductNotAddableException internal constructor(
  cause: SubscriptionOneTimeProductNotAddableError
) : PortOneException(cause.message), UpdateSubscriptionException {
  /** 추가할 수 없는 일회성 상품 아이디 */
  public val productIds: List<String> = cause.productIds
}

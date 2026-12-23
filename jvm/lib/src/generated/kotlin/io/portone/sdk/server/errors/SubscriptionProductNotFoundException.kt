package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionProductNotFoundError
import java.lang.Exception


/** 요청된 구독 상품이 존재하지 않는 경우 */
public class SubscriptionProductNotFoundException internal constructor(
  cause: SubscriptionProductNotFoundError
) : PortOneException(cause.message), ArchiveSubscriptionProductException, CreateSubscriptionCustomerException, CreateSubscriptionException, CreateSubscriptionInvoiceException, GetSubscriptionProductException, PauseSubscriptionProductBillingException, PreRegisterSubscriptionException, ResumeSubscriptionProductBillingException, UnarchiveSubscriptionProductException, UpdateSubscriptionException, UpdateSubscriptionProductException {
}

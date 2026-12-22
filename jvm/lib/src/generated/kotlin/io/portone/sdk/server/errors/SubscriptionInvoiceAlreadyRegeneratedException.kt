package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionInvoiceAlreadyRegeneratedError
import java.lang.Exception


/** 이미 재생성된 구독 인보이스인 경우 */
public class SubscriptionInvoiceAlreadyRegeneratedException internal constructor(
  cause: SubscriptionInvoiceAlreadyRegeneratedError
) : PortOneException(cause.message), RegenerateSubscriptionInvoiceException {
}

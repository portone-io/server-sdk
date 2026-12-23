package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionInvoiceEmailTemplateNotFoundError
import java.lang.Exception


/** 요청된 인보이스 메일 템플릿이 존재하지 않는 경우 */
public class SubscriptionInvoiceEmailTemplateNotFoundException internal constructor(
  cause: SubscriptionInvoiceEmailTemplateNotFoundError
) : PortOneException(cause.message), ActivateSubscriptionInvoiceEmailTemplateException, DeactivateSubscriptionInvoiceEmailTemplateException, DeleteSubscriptionInvoiceEmailTemplateException, GetSubscriptionInvoiceEmailTemplateException, UpdateSubscriptionInvoiceEmailTemplateException {
}

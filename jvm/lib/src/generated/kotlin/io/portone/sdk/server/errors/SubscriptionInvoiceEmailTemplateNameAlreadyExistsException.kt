package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionInvoiceEmailTemplateNameAlreadyExistsError
import java.lang.Exception


/** 상점에 같은 이름의 인보이스 메일 템플릿이 이미 있는 경우 */
public class SubscriptionInvoiceEmailTemplateNameAlreadyExistsException internal constructor(
  cause: SubscriptionInvoiceEmailTemplateNameAlreadyExistsError
) : PortOneException(cause.message), CreateSubscriptionInvoiceEmailTemplateException, UpdateSubscriptionInvoiceEmailTemplateException {
}

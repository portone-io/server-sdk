package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionInvoiceEmailTemplateActiveError
import java.lang.Exception


/** 활성 인보이스 메일 템플릿이라 삭제할 수 없는 경우 */
public class SubscriptionInvoiceEmailTemplateActiveException internal constructor(
  cause: SubscriptionInvoiceEmailTemplateActiveError
) : PortOneException(cause.message), DeleteSubscriptionInvoiceEmailTemplateException {
}

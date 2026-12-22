package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.SubscriptionInvoiceEmailSenderDomainNotVerifiedError
import java.lang.Exception


/** 인증된 발신 도메인이 없어 우리 회사 이메일로 보내는 인보이스 메일 템플릿을 활성 상태로 둘 수 없는 경우 */
public class SubscriptionInvoiceEmailSenderDomainNotVerifiedException internal constructor(
  cause: SubscriptionInvoiceEmailSenderDomainNotVerifiedError
) : PortOneException(cause.message), ActivateSubscriptionInvoiceEmailTemplateException, UpdateSubscriptionInvoiceEmailTemplateException {
}

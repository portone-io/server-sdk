package io.portone.sdk.server.errors

public sealed interface CreateSubscriptionInvoiceEmailTemplateException : SubscriptionInvoiceEmailTemplateException {
  public override val message: String?
}

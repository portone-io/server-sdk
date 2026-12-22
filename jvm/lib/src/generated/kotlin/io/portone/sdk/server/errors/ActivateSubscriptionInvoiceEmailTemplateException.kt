package io.portone.sdk.server.errors

public sealed interface ActivateSubscriptionInvoiceEmailTemplateException : SubscriptionInvoiceEmailTemplateException {
  public override val message: String?
}

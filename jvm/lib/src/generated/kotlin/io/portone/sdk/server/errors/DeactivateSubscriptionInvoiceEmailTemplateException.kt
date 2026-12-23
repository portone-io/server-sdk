package io.portone.sdk.server.errors

public sealed interface DeactivateSubscriptionInvoiceEmailTemplateException : SubscriptionInvoiceEmailTemplateException {
  public override val message: String?
}

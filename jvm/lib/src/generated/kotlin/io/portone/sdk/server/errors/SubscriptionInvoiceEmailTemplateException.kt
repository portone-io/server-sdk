package io.portone.sdk.server.errors

public sealed interface SubscriptionInvoiceEmailTemplateException : SubscriptionException {
  public override val message: String?
}

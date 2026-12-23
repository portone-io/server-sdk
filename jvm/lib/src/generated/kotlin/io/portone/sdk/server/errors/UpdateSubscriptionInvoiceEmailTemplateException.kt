package io.portone.sdk.server.errors

public sealed interface UpdateSubscriptionInvoiceEmailTemplateException : SubscriptionInvoiceEmailTemplateException {
  public override val message: String?
}

package io.portone.sdk.server.errors

public sealed interface DeleteSubscriptionInvoiceEmailTemplateException : SubscriptionInvoiceEmailTemplateException {
  public override val message: String?
}

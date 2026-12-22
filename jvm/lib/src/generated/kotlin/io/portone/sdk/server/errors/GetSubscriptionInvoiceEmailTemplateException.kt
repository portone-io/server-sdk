package io.portone.sdk.server.errors

public sealed interface GetSubscriptionInvoiceEmailTemplateException : SubscriptionInvoiceEmailTemplateException {
  public override val message: String?
}

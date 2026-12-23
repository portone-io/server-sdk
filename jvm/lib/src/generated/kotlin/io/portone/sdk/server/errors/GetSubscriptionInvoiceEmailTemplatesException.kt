package io.portone.sdk.server.errors

public sealed interface GetSubscriptionInvoiceEmailTemplatesException : SubscriptionInvoiceEmailTemplateException {
  public override val message: String?
}

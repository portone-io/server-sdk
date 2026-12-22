package io.portone.sdk.server.errors

public sealed interface CreateSubscriptionInvoiceException : SubscriptionInvoiceException {
  public override val message: String?
}

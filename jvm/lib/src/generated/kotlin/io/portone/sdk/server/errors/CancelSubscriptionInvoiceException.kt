package io.portone.sdk.server.errors

public sealed interface CancelSubscriptionInvoiceException : SubscriptionInvoiceException {
  public override val message: String?
}

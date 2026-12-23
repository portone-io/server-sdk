package io.portone.sdk.server.errors

public sealed interface SubscriptionInvoiceException : SubscriptionException {
  public override val message: String?
}

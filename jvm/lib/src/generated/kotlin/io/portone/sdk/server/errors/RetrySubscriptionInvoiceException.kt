package io.portone.sdk.server.errors

public sealed interface RetrySubscriptionInvoiceException : SubscriptionInvoiceException {
  public override val message: String?
}

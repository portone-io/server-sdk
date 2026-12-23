package io.portone.sdk.server.errors

public sealed interface RegenerateSubscriptionInvoiceException : SubscriptionInvoiceException {
  public override val message: String?
}

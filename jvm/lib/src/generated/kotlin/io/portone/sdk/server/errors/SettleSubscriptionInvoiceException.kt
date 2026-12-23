package io.portone.sdk.server.errors

public sealed interface SettleSubscriptionInvoiceException : SubscriptionInvoiceException {
  public override val message: String?
}

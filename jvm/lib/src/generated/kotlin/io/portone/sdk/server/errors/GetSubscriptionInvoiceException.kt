package io.portone.sdk.server.errors

public sealed interface GetSubscriptionInvoiceException : SubscriptionInvoiceException {
  public override val message: String?
}

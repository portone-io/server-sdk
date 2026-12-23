package io.portone.sdk.server.errors

public sealed interface GetSubscriptionInvoicesAllException : SubscriptionInvoiceException {
  public override val message: String?
}

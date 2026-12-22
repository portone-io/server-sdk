package io.portone.sdk.server.errors

public sealed interface PreviewSubscriptionInvoiceException : SubscriptionException {
  public override val message: String?
}

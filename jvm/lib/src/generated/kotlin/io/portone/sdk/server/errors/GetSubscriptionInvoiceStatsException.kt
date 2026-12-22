package io.portone.sdk.server.errors

public sealed interface GetSubscriptionInvoiceStatsException : SubscriptionInvoiceException {
  public override val message: String?
}

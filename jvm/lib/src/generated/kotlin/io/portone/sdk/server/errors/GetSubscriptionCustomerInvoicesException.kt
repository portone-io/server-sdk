package io.portone.sdk.server.errors

public sealed interface GetSubscriptionCustomerInvoicesException : SubscriptionCustomerException {
  public override val message: String?
}

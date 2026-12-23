package io.portone.sdk.server.errors

public sealed interface SubscriptionCustomerException : SubscriptionException {
  public override val message: String?
}

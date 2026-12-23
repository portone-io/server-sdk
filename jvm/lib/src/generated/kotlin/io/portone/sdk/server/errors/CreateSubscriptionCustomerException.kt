package io.portone.sdk.server.errors

public sealed interface CreateSubscriptionCustomerException : SubscriptionCustomerException {
  public override val message: String?
}

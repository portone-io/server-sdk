package io.portone.sdk.server.errors

public sealed interface UpdateSubscriptionCustomerException : SubscriptionCustomerException {
  public override val message: String?
}

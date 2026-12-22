package io.portone.sdk.server.errors

public sealed interface GetSubscriptionCustomerException : SubscriptionCustomerException {
  public override val message: String?
}

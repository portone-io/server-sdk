package io.portone.sdk.server.errors

public sealed interface GetSubscriptionCustomersException : SubscriptionCustomerException {
  public override val message: String?
}

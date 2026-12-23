package io.portone.sdk.server.errors

public sealed interface DeleteSubscriptionCustomersException : SubscriptionCustomerException {
  public override val message: String?
}

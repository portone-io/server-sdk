package io.portone.sdk.server.errors

public sealed interface GetSubscriptionCustomerSubscriptionsException : SubscriptionCustomerException {
  public override val message: String?
}

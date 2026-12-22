package io.portone.sdk.server.errors

public sealed interface GetSubscriptionDiscountException : SubscriptionDiscountException {
  public override val message: String?
}

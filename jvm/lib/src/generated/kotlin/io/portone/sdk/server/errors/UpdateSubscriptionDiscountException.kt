package io.portone.sdk.server.errors

public sealed interface UpdateSubscriptionDiscountException : SubscriptionDiscountException {
  public override val message: String?
}

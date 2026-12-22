package io.portone.sdk.server.errors

public sealed interface CreateSubscriptionDiscountException : SubscriptionDiscountException {
  public override val message: String?
}

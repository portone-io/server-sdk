package io.portone.sdk.server.errors

public sealed interface SubscriptionDiscountException : SubscriptionException {
  public override val message: String?
}

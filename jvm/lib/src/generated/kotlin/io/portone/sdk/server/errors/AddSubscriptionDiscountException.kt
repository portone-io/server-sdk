package io.portone.sdk.server.errors

public sealed interface AddSubscriptionDiscountException : SubscriptionException {
  public override val message: String?
}

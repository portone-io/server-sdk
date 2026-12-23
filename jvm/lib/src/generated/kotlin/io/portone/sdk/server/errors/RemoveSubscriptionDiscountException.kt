package io.portone.sdk.server.errors

public sealed interface RemoveSubscriptionDiscountException : SubscriptionException {
  public override val message: String?
}

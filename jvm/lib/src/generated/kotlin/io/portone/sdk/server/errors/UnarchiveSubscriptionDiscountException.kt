package io.portone.sdk.server.errors

public sealed interface UnarchiveSubscriptionDiscountException : SubscriptionDiscountException {
  public override val message: String?
}

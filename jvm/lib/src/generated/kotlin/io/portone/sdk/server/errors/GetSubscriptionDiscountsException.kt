package io.portone.sdk.server.errors

public sealed interface GetSubscriptionDiscountsException : SubscriptionDiscountException {
  public override val message: String?
}

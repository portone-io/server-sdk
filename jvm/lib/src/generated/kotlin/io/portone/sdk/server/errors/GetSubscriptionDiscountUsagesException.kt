package io.portone.sdk.server.errors

public sealed interface GetSubscriptionDiscountUsagesException : SubscriptionException {
  public override val message: String?
}

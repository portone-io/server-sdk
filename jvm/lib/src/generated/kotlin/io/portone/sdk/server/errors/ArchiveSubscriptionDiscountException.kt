package io.portone.sdk.server.errors

public sealed interface ArchiveSubscriptionDiscountException : SubscriptionDiscountException {
  public override val message: String?
}

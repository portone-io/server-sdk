package io.portone.sdk.server.errors

public sealed interface UnarchiveSubscriptionProductException : SubscriptionProductException {
  public override val message: String?
}

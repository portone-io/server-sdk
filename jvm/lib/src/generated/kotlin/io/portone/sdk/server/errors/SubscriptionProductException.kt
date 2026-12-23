package io.portone.sdk.server.errors

public sealed interface SubscriptionProductException : SubscriptionException {
  public override val message: String?
}

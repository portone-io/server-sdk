package io.portone.sdk.server.errors

public sealed interface CreateSubscriptionProductException : SubscriptionProductException {
  public override val message: String?
}

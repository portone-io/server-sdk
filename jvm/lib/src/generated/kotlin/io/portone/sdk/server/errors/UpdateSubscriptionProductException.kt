package io.portone.sdk.server.errors

public sealed interface UpdateSubscriptionProductException : SubscriptionProductException {
  public override val message: String?
}

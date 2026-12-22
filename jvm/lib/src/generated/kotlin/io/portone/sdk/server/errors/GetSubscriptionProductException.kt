package io.portone.sdk.server.errors

public sealed interface GetSubscriptionProductException : SubscriptionProductException {
  public override val message: String?
}

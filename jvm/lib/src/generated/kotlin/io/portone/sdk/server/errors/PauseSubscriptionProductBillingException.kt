package io.portone.sdk.server.errors

public sealed interface PauseSubscriptionProductBillingException : SubscriptionProductException {
  public override val message: String?
}

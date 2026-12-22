package io.portone.sdk.server.errors

public sealed interface GetSubscriptionProductsException : SubscriptionProductException {
  public override val message: String?
}

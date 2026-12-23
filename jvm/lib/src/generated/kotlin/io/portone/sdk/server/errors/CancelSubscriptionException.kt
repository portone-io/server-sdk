package io.portone.sdk.server.errors

public sealed interface CancelSubscriptionException : SubscriptionException {
  public override val message: String?
}

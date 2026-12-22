package io.portone.sdk.server.errors

public sealed interface CreateSubscriptionException : SubscriptionException {
  public override val message: String?
}

package io.portone.sdk.server.errors

public sealed interface UpdateSubscriptionException : SubscriptionException {
  public override val message: String?
}

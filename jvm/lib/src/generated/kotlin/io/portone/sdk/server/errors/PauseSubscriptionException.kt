package io.portone.sdk.server.errors

public sealed interface PauseSubscriptionException : SubscriptionException {
  public override val message: String?
}

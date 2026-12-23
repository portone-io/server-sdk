package io.portone.sdk.server.errors

public sealed interface PreRegisterSubscriptionException : SubscriptionException {
  public override val message: String?
}

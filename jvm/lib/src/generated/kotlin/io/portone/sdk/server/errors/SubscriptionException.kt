package io.portone.sdk.server.errors

public sealed interface SubscriptionException : RestException {
  public override val message: String?
}

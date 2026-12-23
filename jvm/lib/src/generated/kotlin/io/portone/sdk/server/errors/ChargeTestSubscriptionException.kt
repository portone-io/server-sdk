package io.portone.sdk.server.errors

public sealed interface ChargeTestSubscriptionException : SubscriptionException {
  public override val message: String?
}

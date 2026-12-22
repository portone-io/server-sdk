package io.portone.sdk.server.errors

public sealed interface GetSubscriptionsException : SubscriptionException {
  public override val message: String?
}

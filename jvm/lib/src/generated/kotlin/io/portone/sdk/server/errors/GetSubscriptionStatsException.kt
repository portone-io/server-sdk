package io.portone.sdk.server.errors

public sealed interface GetSubscriptionStatsException : SubscriptionException {
  public override val message: String?
}

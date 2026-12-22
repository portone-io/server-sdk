package io.portone.sdk.server.errors

public sealed interface ResumeSubscriptionException : SubscriptionException {
  public override val message: String?
}

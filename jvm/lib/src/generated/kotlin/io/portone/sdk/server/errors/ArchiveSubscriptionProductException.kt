package io.portone.sdk.server.errors

public sealed interface ArchiveSubscriptionProductException : SubscriptionProductException {
  public override val message: String?
}

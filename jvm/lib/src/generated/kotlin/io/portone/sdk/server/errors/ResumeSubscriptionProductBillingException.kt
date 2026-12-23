package io.portone.sdk.server.errors

public sealed interface ResumeSubscriptionProductBillingException : SubscriptionProductException {
  public override val message: String?
}

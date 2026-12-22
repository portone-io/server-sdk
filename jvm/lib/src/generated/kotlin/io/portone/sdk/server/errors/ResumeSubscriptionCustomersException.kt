package io.portone.sdk.server.errors

public sealed interface ResumeSubscriptionCustomersException : SubscriptionCustomerException {
  public override val message: String?
}

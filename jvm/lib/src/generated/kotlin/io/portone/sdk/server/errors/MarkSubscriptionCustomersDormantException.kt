package io.portone.sdk.server.errors

public sealed interface MarkSubscriptionCustomersDormantException : SubscriptionCustomerException {
  public override val message: String?
}

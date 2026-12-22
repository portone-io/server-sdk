package io.portone.sdk.server.errors

public sealed interface RevokeSubscriptionCustomerPaymentMethodException : SubscriptionCustomerException {
  public override val message: String?
}

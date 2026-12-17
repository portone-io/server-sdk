package io.portone.sdk.server.errors

public sealed interface RegisterEscrowDeliveryException : PaymentException {
  public override val message: String?
}

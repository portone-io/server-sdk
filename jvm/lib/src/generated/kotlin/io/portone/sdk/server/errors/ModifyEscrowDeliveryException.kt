package io.portone.sdk.server.errors

public sealed interface ModifyEscrowDeliveryException : PaymentException {
  public override val message: String?
}

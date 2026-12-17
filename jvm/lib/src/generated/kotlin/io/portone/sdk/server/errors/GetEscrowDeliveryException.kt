package io.portone.sdk.server.errors

public sealed interface GetEscrowDeliveryException : PaymentException {
  public override val message: String?
}

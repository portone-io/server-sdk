package io.portone.sdk.server.errors

public sealed interface ResendEscrowConfirmationException : PaymentException {
  public override val message: String?
}

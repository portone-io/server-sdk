package io.portone.sdk.server.errors

public sealed interface AcceptEscrowCancellationException : PaymentException {
  public override val message: String?
}

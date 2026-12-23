package io.portone.sdk.server.errors

public sealed interface DeleteIdentityVerificationException : IdentityVerificationException {
  public override val message: String?
}

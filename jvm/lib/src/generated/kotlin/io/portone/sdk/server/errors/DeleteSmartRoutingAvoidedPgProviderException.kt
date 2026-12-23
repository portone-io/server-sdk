package io.portone.sdk.server.errors

public sealed interface DeleteSmartRoutingAvoidedPgProviderException : SmartRoutingException {
  public override val message: String?
}

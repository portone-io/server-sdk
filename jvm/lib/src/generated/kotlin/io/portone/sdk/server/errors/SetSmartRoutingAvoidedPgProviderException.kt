package io.portone.sdk.server.errors

public sealed interface SetSmartRoutingAvoidedPgProviderException : SmartRoutingException {
  public override val message: String?
}

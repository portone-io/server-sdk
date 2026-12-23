package io.portone.sdk.server.errors

public sealed interface GetSmartRoutingAvoidedPgProvidersException : SmartRoutingException {
  public override val message: String?
}

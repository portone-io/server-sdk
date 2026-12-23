package io.portone.sdk.server.errors

public sealed interface SmartRoutingException : RestException {
  public override val message: String?
}

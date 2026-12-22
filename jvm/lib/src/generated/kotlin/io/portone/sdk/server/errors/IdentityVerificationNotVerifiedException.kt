package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.IdentityVerificationNotVerifiedError
import java.lang.Exception


/** 본인인증 건이 인증 완료되지 않은 경우 */
public class IdentityVerificationNotVerifiedException internal constructor(
  cause: IdentityVerificationNotVerifiedError
) : PortOneException(cause.message), DeleteIdentityVerificationException {
}

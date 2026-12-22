package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 본인인증 건이 인증 완료되지 않은 경우 */
@Serializable
@SerialName("IDENTITY_VERIFICATION_NOT_VERIFIED")
internal data class IdentityVerificationNotVerifiedError(
  override val message: String? = null,
) : DeleteIdentityVerificationError.Recognized



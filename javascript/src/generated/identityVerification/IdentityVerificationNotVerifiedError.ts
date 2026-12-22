/** 본인인증 건이 인증 완료되지 않은 경우 */
export type IdentityVerificationNotVerifiedError = {
	type: "IDENTITY_VERIFICATION_NOT_VERIFIED"
	message?: string
}

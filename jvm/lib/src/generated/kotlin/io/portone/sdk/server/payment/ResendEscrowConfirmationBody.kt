package io.portone.sdk.server.payment

import kotlin.String
import kotlinx.serialization.Serializable

/** 구매확정 요청 메일 재발송 입력 정보 */
@Serializable
internal data class ResendEscrowConfirmationBody(
  /** 상점 아이디 */
  val storeId: String? = null,
  /** 이번 발송에만 사용할 이메일 주소 */
  val email: String? = null,
)

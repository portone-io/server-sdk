package io.portone.sdk.server.payment

import kotlin.String
import kotlinx.serialization.Serializable

/** 에스크로 취소 요청 수락 입력 정보 */
@Serializable
internal data class AcceptEscrowCancellationBody(
  /** 상점 아이디 */
  val storeId: String? = null,
  /** 재시도할 때도 같은 값을 사용하는 멱등키 */
  val idempotencyKey: String,
  /** 취소 사유 */
  val reason: String? = null,
)

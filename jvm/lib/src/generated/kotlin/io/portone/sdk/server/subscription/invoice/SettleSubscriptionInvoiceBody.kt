package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoiceSettlementMethod
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 인보이스 수동 완납 입력 정보 */
@Serializable
internal data class SettleSubscriptionInvoiceBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 완납 방법 */
  val method: SubscriptionInvoiceSettlementMethod,
  /**
   * 입금 시각
   *
   * 실제로 돈을 받은 시각입니다. 지금보다 뒤일 수 없습니다.
   */
  val paidAt: @Serializable(InstantSerializer::class) Instant,
  /**
   * 입금자명
   *
   * 1자 이상 256자 이하입니다.
   */
  val depositorName: String? = null,
  /**
   * 메모
   *
   * 완납 처리한 경위를 남겨둘 수 있습니다.
   */
  val memo: String? = null,
)



package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 고객의 인보이스 다건 조회 입력 정보 */
@Serializable
internal data class GetSubscriptionCustomerInvoicesBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 페이지 정보 */
  val page: PageInput,
  /**
   * 조회 시작 일시
   *
   * 청구 일시 기준입니다. 미입력 시 90일 전입니다.
   */
  val from: @Serializable(InstantSerializer::class) Instant? = null,
  /**
   * 조회 종료 일시
   *
   * 청구 일시 기준입니다. 미입력 시 현재입니다.
   */
  val to: @Serializable(InstantSerializer::class) Instant? = null,
)



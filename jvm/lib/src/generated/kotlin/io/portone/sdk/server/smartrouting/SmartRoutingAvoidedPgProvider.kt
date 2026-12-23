package io.portone.sdk.server.smartrouting

import io.portone.sdk.server.common.PgProvider
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlinx.serialization.Serializable

/**
 * 스마트 라우팅 제외 PG사
 *
 * 스마트 라우팅 그룹으로 요청한 결제에서 제외하는 PG사
 */
@Serializable
public data class SmartRoutingAvoidedPgProvider(
  /** PG사 */
  val pgProvider: PgProvider,
  /**
   * 제외 만료 시점
   *
   * 값이 없으면 해제할 때까지 제외합니다.
   */
  val until: @Serializable(InstantSerializer::class) Instant? = null,
)



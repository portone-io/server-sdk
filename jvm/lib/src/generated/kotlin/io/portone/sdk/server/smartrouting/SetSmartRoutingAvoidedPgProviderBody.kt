package io.portone.sdk.server.smartrouting

import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlinx.serialization.Serializable

/** 스마트 라우팅 제외 PG사 등록 입력 정보 */
@Serializable
internal data class SetSmartRoutingAvoidedPgProviderBody(
  /**
   * 제외 만료 시점
   *
   * 현재보다 이후 시점이어야 합니다. 값을 입력하지 않으면 해제할 때까지 제외합니다.
   */
  val until: @Serializable(InstantSerializer::class) Instant? = null,
)



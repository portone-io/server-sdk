package io.portone.sdk.server.smartrouting

import io.portone.sdk.server.smartrouting.SmartRoutingAvoidedPgProvider
import kotlinx.serialization.Serializable

/** 스마트 라우팅 제외 PG사 다건 조회 성공 응답 */
@Serializable
public data class GetSmartRoutingAvoidedPgProvidersResponse(
  /** 제외 중인 PG사 리스트 */
  val items: List<SmartRoutingAvoidedPgProvider>,
)



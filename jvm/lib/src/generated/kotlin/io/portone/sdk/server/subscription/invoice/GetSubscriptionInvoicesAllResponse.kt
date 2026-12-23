package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.PageInfo
import io.portone.sdk.server.common.SubscriptionInvoice
import kotlinx.serialization.Serializable

/** 구독 인보이스 다건 조회 성공 응답 */
@Serializable
public data class GetSubscriptionInvoicesAllResponse(
  /** 조회된 인보이스 리스트 */
  val items: List<SubscriptionInvoice>,
  /** 페이지 정보 */
  val page: PageInfo,
)



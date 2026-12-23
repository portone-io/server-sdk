package io.portone.sdk.server.subscription.invoiceemailtemplate

import io.portone.sdk.server.common.PageInput
import kotlin.String
import kotlinx.serialization.Serializable

/** 인보이스 메일 템플릿 다건 조회 입력 정보 */
@Serializable
internal data class GetSubscriptionInvoiceEmailTemplatesBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 페이지 정보 */
  val page: PageInput,
)



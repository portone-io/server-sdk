package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.SubscriptionDiscountApplication
import io.portone.sdk.server.common.SubscriptionInvoiceEmailLocale
import io.portone.sdk.server.common.SubscriptionItem
import io.portone.sdk.server.common.SubscriptionPaymentOptions
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 생성 입력 정보 */
@Serializable
internal data class CreateSubscriptionBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /**
   * 구독 아이디
   *
   * 미입력 시 자동 생성됩니다.
   */
  val id: String? = null,
  /** 고객 아이디 */
  val customerId: String,
  /**
   * 구독 항목
   *
   * 정기 과금 상품이 하나 이상 있어야 합니다.
   */
  val items: List<SubscriptionItem>,
  /**
   * 붙일 할인
   *
   * 할인마다 적용 범위와 지속 방식을 정합니다.
   */
  val discounts: List<SubscriptionDiscountApplication>? = null,
  /**
   * 청구 시작일
   *
   * 미입력 시 오늘입니다. 지난 날짜는 입력할 수 없습니다.
   * (yyyy-MM-dd)
   */
  val billStartDate: String? = null,
  /**
   * 구독 종료일
   *
   * 구독이 끝나는 날로, 청구 시작일보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. 미입력 시 무기한입니다.
   * (yyyy-MM-dd)
   */
  val endDate: String? = null,
  /**
   * 인보이스 메일 발송 여부
   *
   * 미입력 시 고객 이메일이 있으면 발송합니다.
   */
  val sendInvoiceEmail: Boolean? = null,
  /** 사용자 정의 데이터 */
  val metadata: Map_String? = null,
  /**
   * 결제 옵션
   *
   * 매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
   */
  val paymentOptions: SubscriptionPaymentOptions? = null,
  /**
   * 메모
   *
   * 고객사 내부 메모입니다.
   */
  val memo: String? = null,
  /**
   * 인보이스 메일 언어
   *
   * 결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.
   */
  val invoiceEmailLocale: SubscriptionInvoiceEmailLocale? = null,
)



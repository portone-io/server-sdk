package io.portone.sdk.server.common

import io.portone.sdk.server.common.Currency
import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.SubscriptionDiscountUsage
import io.portone.sdk.server.common.SubscriptionEndReason
import io.portone.sdk.server.common.SubscriptionInterval
import io.portone.sdk.server.common.SubscriptionInvoiceEmailLocale
import io.portone.sdk.server.common.SubscriptionItem
import io.portone.sdk.server.common.SubscriptionPaymentOptions
import io.portone.sdk.server.common.SubscriptionStatus
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 */
@Serializable
public data class Subscription(
  /**
   * 구독 아이디
   *
   * 고객사가 직접 부여하거나 미입력 시 자동 생성됩니다.
   */
  val id: String,
  /**
   * 고객 아이디
   *
   * 청구에는 이 고객의 현재 빌링키를 사용합니다.
   */
  val customerId: String,
  /** 구독 항목 */
  val items: List<SubscriptionItem>,
  /**
   * 청구 주기
   *
   * 담긴 정기 상품들의 공통 주기입니다. 일회성 상품만 담긴 구독에는 없습니다.
   */
  val interval: SubscriptionInterval? = null,
  /**
   * 통화
   *
   * 청구 통화입니다. 담긴 상품들의 통화와 같고, 시작한 구독은 통화가 바뀌지 않습니다.
   */
  val currency: Currency,
  /**
   * 청구 시작일
   *
   * 구독 시작일이자 청구 기준일의 최초 출처입니다. 사전 등록한 구독은 구독 등록이 끝난 날로 정해지며, 그 전에는 없습니다.
   * (yyyy-MM-dd)
   */
  val billStartDate: String? = null,
  /**
   * 구독 종료일
   *
   * 구독이 끝나는 날입니다. 이날과 그 뒤로는 청구하지 않고, 이날이 되면 구독을 종료합니다. 없으면 무기한입니다.
   * (yyyy-MM-dd)
   */
  val endDate: String? = null,
  /**
   * 청구 기준일
   *
   * 이후 회차를 계산하는 기준입니다. 정기결제일을 옮기면 이 값이 바뀝니다. 사전 등록한 구독은 구독 등록 전에는 없습니다.
   * (yyyy-MM-dd)
   */
  val anchorDate: String? = null,
  /**
   * 청구 기준 시각
   *
   * 구독을 만든 시각(사전 등록한 구독은 구독 등록이 끝난 시각)으로 정해지며 고객사가 입력하지 않습니다. 구독 등록 전에는 없습니다.
   */
  val anchorTime: String? = null,
  /** 마지막 청구 시각 */
  val lastBilledAt: @Serializable(InstantSerializer::class) Instant? = null,
  /**
   * 다음 청구 예정 시각
   *
   * 일시중지·종료 상태이거나 사전 등록 후 구독 등록 전이면 없습니다.
   */
  val nextBillingAt: @Serializable(InstantSerializer::class) Instant? = null,
  /** 붙어 있는 할인 */
  val discounts: List<SubscriptionDiscountUsage>,
  /** 인보이스 메일 발송 여부 */
  val sendInvoiceEmail: Boolean,
  /** 구독 상태 */
  val status: SubscriptionStatus,
  /** 종료 시각 */
  val endedAt: @Serializable(InstantSerializer::class) Instant? = null,
  /** 종료 사유 */
  val endReason: SubscriptionEndReason? = null,
  /** 사용자 정의 데이터 */
  val metadata: Map_String,
  /** 결제 옵션 */
  val paymentOptions: SubscriptionPaymentOptions,
  /**
   * 테스트 여부
   *
   * 고객이 테스트 채널 빌링키를 쓰면 true입니다. 고객이 빌링키를 등록한 적이 없으면 없습니다.
   */
  val isTest: Boolean? = null,
  /**
   * 메모
   *
   * 고객사 내부 메모입니다.
   */
  val memo: String? = null,
  /**
   * 인보이스 메일 언어
   *
   * 지정하지 않았으면 없습니다. 이때 메일은 한국어로 보냅니다.
   */
  val invoiceEmailLocale: SubscriptionInvoiceEmailLocale? = null,
  /** 생성 시각 */
  val createdAt: @Serializable(InstantSerializer::class) Instant,
  /** 수정 시각 */
  val updatedAt: @Serializable(InstantSerializer::class) Instant,
)



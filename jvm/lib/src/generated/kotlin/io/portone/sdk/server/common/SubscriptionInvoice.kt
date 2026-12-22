package io.portone.sdk.server.common

import io.portone.sdk.server.common.Currency
import io.portone.sdk.server.common.SubscriptionInvoiceDiscountLine
import io.portone.sdk.server.common.SubscriptionInvoiceItem
import io.portone.sdk.server.common.SubscriptionInvoiceMethod
import io.portone.sdk.server.common.SubscriptionInvoicePayment
import io.portone.sdk.server.common.SubscriptionInvoiceSettlement
import io.portone.sdk.server.common.SubscriptionInvoiceSource
import io.portone.sdk.server.common.SubscriptionInvoiceStatus
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 인보이스 */
@Serializable
public data class SubscriptionInvoice(
  /** 인보이스 아이디 */
  val id: String,
  /** 구독 아이디 */
  val subscriptionId: String,
  /** 고객 아이디 */
  val customerId: String,
  /**
   * 청구 회차
   *
   * 수동 청구로 만든 인보이스에는 없습니다.
   */
  val sequence: Int? = null,
  /**
   * 재생성 차수
   *
   * 같은 회차를 다시 생성할 때마다 1씩 늘어납니다.
   */
  val regenerationSeq: Int,
  /** 인보이스 상태 */
  val status: SubscriptionInvoiceStatus,
  /** 생성 경로 */
  val source: SubscriptionInvoiceSource,
  /** 청구 일시 */
  val billingAt: @Serializable(InstantSerializer::class) Instant,
  /** 청구 항목 */
  val items: List<SubscriptionInvoiceItem>,
  /** 적용된 할인 내역 */
  val discounts: List<SubscriptionInvoiceDiscountLine>,
  /** 통화 */
  val currency: Currency,
  /** 공급가액 */
  val supplyAmount: Long,
  /**
   * 부가세
   *
   * KRW에서만 계산하며 다른 통화는 0입니다. 면세 금액에는 붙지 않습니다.
   */
  val vatAmount: Long,
  /**
   * 면세 금액
   *
   * 청구 총액 중 면세 금액입니다. 면세 상품이 없으면 0입니다.
   */
  val taxFreeAmount: Long,
  /** 청구 총액 */
  val totalAmount: Long,
  /** 결제 수단 */
  val method: SubscriptionInvoiceMethod,
  /**
   * 결제 정보
   *
   * 결제를 시도하기 전이거나 0원 청구, 수동 완납이면 없습니다.
   */
  val payment: SubscriptionInvoicePayment? = null,
  /**
   * 테스트 여부
   *
   * 인보이스를 발행한 시점 고객의 테스트 여부입니다.
   */
  val isTest: Boolean,
  /**
   * 수동 완납 정보
   *
   * 수동 완납한 인보이스에만 존재합니다.
   */
  val settlement: SubscriptionInvoiceSettlement? = null,
  /**
   * 고객 이름
   *
   * 목록·단건 조회에서만 존재합니다.
   */
  val customerName: String? = null,
  /** 메모 */
  val memo: String? = null,
  /** 결제 완료 시각 */
  val paidAt: @Serializable(InstantSerializer::class) Instant? = null,
  /** 취소 시각 */
  val canceledAt: @Serializable(InstantSerializer::class) Instant? = null,
  /** 생성 시각 */
  val createdAt: @Serializable(InstantSerializer::class) Instant,
  /** 수정 시각 */
  val updatedAt: @Serializable(InstantSerializer::class) Instant,
)



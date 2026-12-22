package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.Currency
import io.portone.sdk.server.common.SubscriptionInvoicePaymentFailureReason
import io.portone.sdk.server.serializers.InstantSerializer
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceTimestampType
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 인보이스 조회 조건
 *
 * 번호·고객명 검색도 기간 안에서 찾습니다.
 */
@Serializable
public data class SubscriptionInvoiceFilterInput(
  /**
   * 조회 기준 시점
   *
   * 미입력 시 생성 일시 기준입니다.
   */
  val timestampType: SubscriptionInvoiceTimestampType? = null,
  /**
   * 조회 시작 일시
   *
   * 미입력 시 조회 종료 일시가 속한 달의 1일(KST)입니다.
   */
  val from: @Serializable(InstantSerializer::class) Instant? = null,
  /**
   * 조회 종료 일시
   *
   * 미입력 시 현재입니다.
   */
  val to: @Serializable(InstantSerializer::class) Instant? = null,
  /** 통화 리스트 */
  val currencies: List<Currency>? = null,
  /** 인보이스 아이디 */
  val invoiceId: String? = null,
  /** 고객 아이디 */
  val customerId: String? = null,
  /** 구독 아이디 */
  val subscriptionId: String? = null,
  /**
   * 상품 아이디
   *
   * 청구 시점 항목에 이 상품이 있는 인보이스를 조회합니다. 상품 없이 입력한 수동 청구 항목은 해당하지 않습니다.
   */
  val productId: String? = null,
  /**
   * 고객 이름
   *
   * 부분 일치이며 2글자 이상 입력합니다.
   */
  val customerName: String? = null,
  /**
   * 테스트 인보이스 여부
   *
   * true면 테스트 인보이스만, 미입력이거나 false면 라이브 인보이스만 조회합니다.
   */
  val isTest: Boolean? = null,
  /**
   * 결제 실패 사유 리스트
   *
   * 결제 실패 상태 인보이스를 마지막 실패 사유로 거릅니다. 다른 상태의 인보이스에는 적용되지 않습니다. 다건 조회에서 인보이스 상태 리스트를 입력했다면 결제 실패 상태가 포함되어야 합니다.
   */
  val failureReasons: List<SubscriptionInvoicePaymentFailureReason>? = null,
)



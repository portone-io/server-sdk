package io.portone.sdk.server.common

import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.SubscriptionCustomerBillingKeyMethod
import io.portone.sdk.server.common.SubscriptionCustomerCard
import io.portone.sdk.server.common.SubscriptionCustomerEasyPay
import io.portone.sdk.server.common.SubscriptionCustomerStatus
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 고객
 *
 * 구독 결제의 대상이 되는 고객입니다. 고객당 빌링키는 하나입니다.
 */
@Serializable
public data class SubscriptionCustomer(
  /**
   * 고객 아이디
   *
   * 고객사가 직접 부여합니다.
   */
  val id: String,
  /** 고객명 */
  val name: String,
  /**
   * 이메일
   *
   * 결제 결과 인보이스를 받는 주소입니다.
   */
  val email: String? = null,
  /** 휴대폰 번호 */
  val phoneNumber: String? = null,
  /** 사업자등록번호 */
  val businessRegistrationNumber: String? = null,
  /** 고객 상태 */
  val status: SubscriptionCustomerStatus,
  /**
   * 현재 빌링키
   *
   * 해지하면 없어집니다.
   */
  val billingKey: String? = null,
  /**
   * 현재 빌링키의 결제수단
   *
   * 빌링키가 없으면 없습니다.
   */
  val billingKeyMethod: SubscriptionCustomerBillingKeyMethod? = null,
  /**
   * 현재 빌링키의 카드
   *
   * 빌링키가 없거나 결제사가 카드 정보를 주지 않았으면 없습니다. 간편결제에 등록한 카드는 easyPay에 있습니다.
   */
  val card: SubscriptionCustomerCard? = null,
  /**
   * 현재 빌링키의 간편결제 정보
   *
   * 현재 빌링키가 간편결제일 때만 있습니다.
   */
  val easyPay: SubscriptionCustomerEasyPay? = null,
  /**
   * 테스트 여부
   *
   * 테스트 채널 빌링키를 쓰는 고객이면 true입니다. 처음 등록한 빌링키로 정해지며 바뀌지 않습니다. 빌링키를 해지해도 유지되고, 빌링키를 등록한 적이 없으면 없습니다.
   */
  val isTest: Boolean? = null,
  /** 사용자 정의 데이터 */
  val metadata: Map_String,
  /**
   * 메모
   *
   * 고객사 내부 메모입니다.
   */
  val memo: String? = null,
  /** 생성 시각 */
  val createdAt: @Serializable(InstantSerializer::class) Instant,
  /** 수정 시각 */
  val updatedAt: @Serializable(InstantSerializer::class) Instant,
)



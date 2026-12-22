package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.SubscriptionInvoiceEmailLocale
import io.portone.sdk.server.common.SubscriptionItem
import io.portone.sdk.server.subscription.UpdateSubscriptionBodyPaymentOptions
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 수정 입력 정보
 *
 * 입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
 */
@Serializable
internal data class UpdateSubscriptionBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /**
   * 구독 항목
   *
   * 전체 교체입니다. 추가·삭제·수량 변경을 한 번에 보냅니다. 정기 과금 상품이 하나 이상 있어야 하고, 담긴 정기 상품들의 청구 주기와 담긴 상품들의 통화가 같아야 합니다. 시작한 구독은 청구 주기나 통화가 다른 상품으로 바꿀 수 없고, 사전 등록 상태(구독 등록 전)에서는 새 상품의 청구 주기와 통화를 따릅니다. 통화가 바뀔 때 통화가 다른 정액 할인이 붙어 있으면 바꿀 수 없으니 할인을 먼저 떼어야 합니다. 일회성 상품은 첫 회차에만 청구되므로, 첫 회차를 청구한 뒤에는 일회성 상품을 새로 담을 수 없습니다.
   */
  val items: List<SubscriptionItem>? = null,
  /**
   * 구독 종료일
   *
   * 구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. null을 보내면 무기한이 됩니다.
   * (yyyy-MM-dd)
   */
  val endDate: String? = null,
  /**
   * 인보이스 메일 발송 여부
   *
   * null을 보내도 무시됩니다.
   */
  val sendInvoiceEmail: Boolean? = null,
  /**
   * 다음 청구일
   *
   * 정기결제일을 옮깁니다. 오늘보다 뒤이고 종료일보다 앞이어야 하며, 지정한 날짜가 새 청구 기준일이 됩니다. 기준 시각과 회차 번호는 유지됩니다. 사전 등록한 구독은 구독 등록 전에 지정할 수 없습니다. null을 보내도 무시됩니다.
   * (yyyy-MM-dd)
   */
  val nextBillingDate: String? = null,
  /**
   * 사용자 정의 데이터
   *
   * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
   */
  val metadata: Map_String? = null,
  /**
   * 결제 옵션
   *
   * 입력한 필드만 고치고, null을 보낸 필드는 지웁니다. 다음 결제와 실패한 인보이스의 재시도부터 반영됩니다. 고객에게 등록된 결제수단이 있으면 고친 값으로 결제할 수 있는지 미리 확인하고, 결제할 수 없으면 수정하지 않습니다. 결제 옵션 자체에 null을 보내면 무시됩니다.
   */
  val paymentOptions: UpdateSubscriptionBodyPaymentOptions? = null,
  /**
   * 메모
   *
   * 고객사 내부 메모입니다. null을 보내면 지웁니다.
   */
  val memo: String? = null,
  /**
   * 인보이스 메일 언어
   *
   * 다음에 보내는 결제 결과 메일부터 반영됩니다. null을 보내면 지우고, 이후 메일은 한국어로 보냅니다.
   */
  val invoiceEmailLocale: SubscriptionInvoiceEmailLocale? = null,
)



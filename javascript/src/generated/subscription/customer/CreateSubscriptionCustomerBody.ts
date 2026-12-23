import type { Map_String } from "./../../common/Map_String"
import type { SubscriptionCustomerCreateSubscriptionInput } from "./../../subscription/customer/SubscriptionCustomerCreateSubscriptionInput"
/** 구독 고객 등록 입력 정보 */
export type CreateSubscriptionCustomerBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/**
	 * 고객 아이디
	 *
	 * 미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신하고, createOnly가 true면 갱신하지 않고 실패합니다.
	 */
	id?: string
	/**
	 * 고객명
	 *
	 * 신규 고객이면 필수입니다.
	 */
	name?: string
	/** 이메일 */
	email?: string
	/** 휴대폰 번호 */
	phoneNumber?: string
	/** 사업자등록번호 */
	businessRegistrationNumber?: string
	/**
	 * 등록할 빌링키
	 *
	 * 해당 상점에서 발급된 카드·페이팔·간편결제 빌링키여야 합니다. 미입력 시 결제수단 없이 고객만 등록하며, 기존 고객이면 빌링키를 바꾸지 않습니다. 구독을 함께 만들려면 필수입니다.
	 */
	billingKey?: string
	/**
	 * 사용자 정의 데이터
	 *
	 * 입력한 값으로 전체를 교체합니다.
	 */
	metadata?: Map_String
	/**
	 * 메모
	 *
	 * 고객사 내부 메모입니다.
	 */
	memo?: string
	/**
	 * 함께 만들 구독
	 *
	 * 입력하면 고객 등록과 구독 생성을 한 번에 처리합니다. 구독 생성이 실패하면 고객도 만들지 않습니다.
	 */
	subscription?: SubscriptionCustomerCreateSubscriptionInput
	/**
	 * 신규 등록 전용 여부
	 *
	 * true면 새 고객만 등록합니다. 입력한 아이디의 고객이 이미 있으면 갱신하지 않고 실패합니다. 미입력 시 false입니다.
	 */
	createOnly?: boolean
}

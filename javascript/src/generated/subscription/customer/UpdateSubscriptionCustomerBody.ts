import type { Map_String } from "./../../common/Map_String"
/**
 * 구독 고객 정보 수정 입력 정보
 *
 * 입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
 */
export type UpdateSubscriptionCustomerBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/**
	 * 고객명
	 *
	 * null을 보내도 무시됩니다.
	 */
	name?: string
	/**
	 * 이메일
	 *
	 * 변경은 다음 인보이스 메일부터 반영됩니다. null을 보내면 지웁니다.
	 */
	email?: string
	/**
	 * 휴대폰 번호
	 *
	 * null을 보내면 지웁니다.
	 */
	phoneNumber?: string
	/**
	 * 사업자등록번호
	 *
	 * null을 보내면 지웁니다.
	 */
	businessRegistrationNumber?: string
	/**
	 * 사용자 정의 데이터
	 *
	 * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
	 */
	metadata?: Map_String
	/**
	 * 메모
	 *
	 * 고객사 내부 메모입니다. null을 보내면 지웁니다.
	 */
	memo?: string
}

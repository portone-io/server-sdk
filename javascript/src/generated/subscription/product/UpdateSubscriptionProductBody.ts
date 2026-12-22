import type { Map_String } from "./../../common/Map_String"
import type { SubscriptionProductTaxType } from "./../../common/SubscriptionProductTaxType"
/**
 * 구독 상품 수정 입력 정보
 *
 * 입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
 */
export type UpdateSubscriptionProductBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 상품명 */
	name?: string
	/**
	 * 상품 설명
	 *
	 * null을 보내면 지웁니다.
	 */
	description?: string
	/**
	 * 상품 가격
	 * (int64)
	 */
	amount?: number
	/**
	 * 과세 구분
	 *
	 * 변경하면 이후에 생성되는 인보이스부터 반영됩니다.
	 */
	taxType?: SubscriptionProductTaxType
	/**
	 * 사용자 정의 데이터
	 *
	 * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
	 */
	metadata?: Map_String
}

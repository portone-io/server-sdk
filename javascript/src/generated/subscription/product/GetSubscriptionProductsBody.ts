import type { Map_String } from "./../../common/Map_String"
import type { PageInput } from "./../../common/PageInput"
import type { SortOrder } from "./../../common/SortOrder"
import type { SubscriptionProductPricingType } from "./../../subscription/product/SubscriptionProductPricingType"
import type { SubscriptionProductSortBy } from "./../../subscription/product/SubscriptionProductSortBy"
import type { SubscriptionProductTaxType } from "./../../common/SubscriptionProductTaxType"
/** 구독 상품 다건 조회 입력 정보 */
export type GetSubscriptionProductsBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 페이지 정보 */
	page: PageInput
	/**
	 * 보관한 상품 포함 여부
	 *
	 * 미입력이거나 true면 보관한 상품도 포함해 조회하고, false면 보관하지 않은 상품만 조회합니다.
	 */
	archived?: boolean
	/**
	 * 보관한 상품만 조회 여부
	 *
	 * true면 보관한 상품만 조회하며, 보관한 상품 포함 여부 입력은 무시합니다.
	 */
	archivedOnly?: boolean
	/**
	 * 과금 유형 리스트
	 *
	 * 미입력 시 모든 과금 유형을 조회합니다.
	 */
	pricingTypes?: SubscriptionProductPricingType[]
	/**
	 * 과세 구분 리스트
	 *
	 * 미입력 시 모든 과세 구분을 조회합니다.
	 */
	taxTypes?: SubscriptionProductTaxType[]
	/**
	 * 청구 중지 여부
	 *
	 * true면 청구가 중지된 상품만, false면 청구 중인 상품만 조회합니다. 미입력 시 모두 조회합니다.
	 */
	billingPaused?: boolean
	/**
	 * 사용자 정의 데이터
	 *
	 * 입력한 key-value가 모두 일치하는 상품만 조회합니다.
	 */
	metadata?: Map_String
	/**
	 * 정렬 기준
	 *
	 * 미입력 시 생성 일시입니다. 값이 같은 상품은 생성 일시 내림차순으로 정렬합니다.
	 */
	sortBy?: SubscriptionProductSortBy
	/**
	 * 정렬 방향
	 *
	 * 미입력 시 내림차순입니다.
	 */
	sortOrder?: SortOrder
}

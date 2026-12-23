# @portone/server-sdk

## 0.21.0

### Minor Changes

- 79be328: API 업데이트
  
  - 구독(Subscription) API 추가: 구독 고객(`/customers`), 구독 상품(`/products`), 구독 할인(`/discounts`), 구독(`/subscriptions`), 구독 인보이스(`/invoices`), 인보이스 메일 템플릿(`/invoice-email-templates`) 관리 및 집계 조회
  - 결제 세션 API 추가: 결제 세션 생성/조회/종료 (`/payment-sessions`)
  - 체크아웃 프로필 결제 수단 목록 조회 API 추가 (`GET /checkout-profiles/evaluate`)
  - 스마트 라우팅 제외 PG사 조회/등록/해제 API 추가 (`/smart-routing/avoided-pg-providers`)
  - 본인인증 삭제 API 추가 (`DELETE /identity-verifications/{identityVerificationId}`)
  - 결제 건에 `cashReceiptIssuanceStatus`(현금영수증 발행여부), `receiptUrlWithoutAuthentication`(본인인증 없이 열람 가능한 영수증 URL) 필드 추가
  - 결제 취소 건에 `kcpCouponDiscountAmount` 필드 추가, 성공한 취소 건에 `receiptUrlWithoutAuthentication` 필드 추가
  - 결제 취소 시 `MaxCancelCountReachedError` 에러 추가
  - 페이먼트월 배송 정보 등록 시 `ForbiddenError` 에러 추가
  - 수기 정산건 생성 시 `PlatformNegativeAmountNotAllowedError` 에러 추가
  - 플랫폼 설정에 `manualSettlementPerTransfer` 필드 추가
  - `CashReceiptInput`에 `customerIdentityNumberType` 필드 추가
  - `PgProvider`에 `INNOPAY`, `HECTO_GLOBAL`, `PAYLETTER` 추가, `PgCompany`에 `INNOPAY` 추가
  - `EasyPayProvider`에 `GOOGLE_PAY`, `ROCKET_PAY` 추가
  - `ReconciliationPgProvider`에 `INNOPAY`, `GALAXIA`, `KOMOJU`, `GRAB`, `ATOME`, `PAYME`, `INICIS_JP`, `PAYLETTER` 추가
  - `PaymentScheduleSortBy`에 `STATUS_TIMESTAMP` 추가
  - `IssueCashReceiptCustomerInputIdentityNumberType` 정의부 위치를 `common`으로 이동

### Patch Changes

- 8ecf171: 클라이언트에 설정한 `storeId`가 쿼리 파라미터에도 적용되도록 수정했습니다. API 호출 시 지정한 `storeId`가 우선 적용됩니다.

## 0.20.4

### Patch Changes

- 3200df6: JSR로 설치한 SDK의 API 요청에서 `User-Agent` 헤더에 SDK 이름과 버전을 포함하도록 수정했습니다.

## 0.20.3

### Patch Changes

- 7a9baec: API 경로 매개변수가 빈 문자열이면 요청을 보내기 전에 `RangeError`를 발생시킵니다.

## 0.20.2

### Patch Changes

- ad07451: JSR 배포 시 라이선스 검증을 통과하도록 JSR 패키지 메타데이터의 라이선스 식별자를 `Apache-2.0`으로 수정했습니다.

## 0.20.1

### Patch Changes

- 81aa1b8: API 경로 매개변수 값이 정확히 `.` 또는 `..`이면 요청을 보내기 전에 `RangeError`를 발생시킵니다.

## 0.20.0

### Minor Changes

- 4d5ea19: 결제건 조회 시 origin 필드 추가
- 4d5ea19: 웹훅을 발송하는 API에 skipWebhook 파라미터 추가
- 4d5ea19: PaymentNotfoundError, BillinbgKeyPaymentInput 정의부 위치 수정
- 4d5ea19: 해외 간편결제 수단 코드 추가
- 4d5ea19: 페이먼트월 배송 정보 등록 API 추가

## 0.19.0

### Minor Changes

- b6c803c: API 업데이트

  - 결제 취소 요청 취소 API(`stopPaymentCancellation`) 추가 및 `PaymentCancellationNotFoundError`, `PaymentCancellationNotPendingError` 에러 추가
  - PG사 카드 프로모션 조회 API(`getPgCardPromotions`) 추가
  - 거래대사 부가세 내역 조회 API(`getPaymentReconciliationSettlementVatReport`, `getPaymentReconciliationTransactionVatReport`) 추가
  - 세금계산서 다건 조회에 `sort`(정렬 조건) 추가
  - 결제 취소 시 `refundEmail`(환불 이메일), `skipWebhook`(웹훅 생략 여부) 필드 추가
  - 결제 완료 건에 `cancellations`(결제 취소 요청 내역) 필드 추가
  - 수기 결제 입력에 `bypass` 필드 추가
  - 현금영수증 발급 고객 정보에 `identityNumberType`(고객 식별값 유형) 필드 추가
  - 본인인증 내역에 `pgTxId` 필드 추가
  - 암호화폐 결제수단(`PaymentMethodCrypto`, `PaymentMethodType.CRYPTO`) 추가
  - `PgProvider`에 `MOBILIANS_V2`, `TRIPLE_A`, `PgCompany`에 `TRIPLE_A`, `EasyPayProvider`에 `MONEYTREE` 추가
  - `PaymentWebhookTrigger`에 `ASYNC_PAY_PENDING` 추가
  - `DateRange`를 `platform`에서 `common`으로 이동

## 0.18.0

### Minor Changes

- 9cbf868: 플랫폼 API 변경
- 9cbf868: 수동매입 API 추가
- 9cbf868: 수협중앙회 은행 코드 추가

### Patch Changes

- 33b449e: @biomejs/biome, @types/node, typedoc, typescript 의존성 업데이트

## 0.18.0

### Minor Changes

- 00f7634: 빌링키 삭제 시 requester 필드 추가

### Patch Changes

- 00f7634: 의존성 업데이트

## 0.17.0

### Minor Changes

- 00f7634: 빌링키 삭제 시 requester 필드 추가

### Patch Changes

- 00f7634: 의존성 업데이트

## 0.16.0

### Minor Changes

- 2f9addb: API 업데이트

  - 세금계산서(B2B) API 추가: 임시 저장/수정, 발행 승인, 즉시 정발행, 역발행 요청/취소/거부, 국세청 즉시 전송, 조회/다건 조회/삭제, 첨부파일, 팝업·프린트·PDF URL 조회, 엑셀 다운로드, 일괄 세금계산서 조회
  - 결제·빌링키 수동 승인 API(`confirmPayment`, `confirmBillingKey`, `confirmBillingKeyIssueAndPay`) 추가
  - 결제 이벤트 커서 기반 대용량 다건 조회 API(`getAllPaymentEventsByCursor`) 추가
  - 플랫폼 일괄 이체 내역 다건 조회 API(`getPlatformBulkAccountTransfers`) 추가
  - `InformationMismatchError`, `InvalidPaymentTokenError`, `BillingKeyAlreadyIssuedError` 에러 추가
  - 고객 정보에 `birthMonth`, `birthDay` 필드 추가 및 현금영수증 다건 조회 필터에 `types` 추가
  - 플랫폼 지급 건에 세금계산서·정산 내역서 정보 및 관련 필터 추가, 계좌 이체 내역에 상태(`status`)·계좌 아이디 등 필드와 필터 추가
  - `PlatformPayoutStatus`에 `CONFIRMED`, `PlatformPartnerSettlementStatus`에 `CANCELLED`, `CONFIRMED`, `PlatformBulkTaskType`에 `SEND_PAYOUT_SETTLEMENT_STATEMENTS` 추가
  - 가상계좌 수기 결제 시 `cashReceipt`를 선택 입력으로 변경
  - **[Breaking]** `PlatformBulkPayoutStatus`에서 `SCHEDULED`, `STOPPED` 제거(`POST_PROCESS_PENDING` 추가) 및 `PlatformBulkPayout`의 `arePayoutsGenerated`, `scheduledAt` 필드 제거
  - **[Breaking]** 계좌 이체 상태 타입 `Status`를 `PlatformAccountTransferStatus`로 이름 변경, `PlatformWithdrawalAccountTransfer.sequenceNumber`를 선택 필드로 변경
  - **[Breaking]** `B2bExternalServiceError`, `B2bNotEnabledError`를 `platform/company`에서 `b2b`로 이동

### Patch Changes

- 2f9addb: 의존성 업데이트

## 0.15.0

### Minor Changes

- e23d70a: API 업데이트

  - 결제 언어(`locale`) 필드를 빌링키 결제 입력에 추가
  - 편의점 결제 상세 정보에 브랜드, 결제 확인/접수 번호, 결제 마감 시간 필드 추가
  - 결제 예약 건 필터에 `isForTest` 추가
  - 플랫폼 설정에 `supportsMultipleOrderTransfersPerPartner`, `adjustSettlementDateAfterHolidayIfEarlier`, `deductWht`, `settlementAmountType` 추가
  - 플랫폼 정산건 생성 시 `settlementDate`(정산일)·`settlementTaxFreeAmount`(정산 면세 금액) 입력 및 `PlatformSettlementDateEarlierThanSettlementStartDateError` 에러 추가
  - 플랫폼 지급 건에 공급가액·면세·부가세·실패 사유 등 필드 추가, 계좌 이체 필터 확장
  - `PgProvider`에 `INICIS_JP`, `PAYLETTER_GLOBAL`, `PgCompany`에 `PAYLETTER`, `EasyPayProvider`에 `AMAZONPAY`, `RAKUTENPAY`, `DBARAI`, `AUPAY`, `MERPAY` 추가
  - **[Breaking]** 플랫폼 업데이트 API(`updatePlatform`) 및 `Platform.settlementRule` 제거
  - **[Breaking]** 계좌 이체 유형 `PlatformPartnerPayoutAccountTransfer`, `PlatformRemitAccountTransfer`를 `PlatformWithdrawalAccountTransfer`로 통합(`PlatformAccountTransferType.WITHDRAWAL`)
  - **[Breaking]** `PlatformOrderSettlementAmount`의 `supply`, `taxFree`를 `settlementTaxFree`로 대체

### Patch Changes

- da25b4f: 의존성 업데이트

## 0.14.0

### Minor Changes

- 8086e4a: API 업데이트

  - B2B 사업자 정보 다건 조회 API(`getB2bBusinessInfos`) 추가

### Patch Changes

- 79388f9: 의존성 업데이트

## 0.13.0

### Minor Changes

- 29fd545: additionalProperties가 Record 형식으로 처리되도록 수정
- 29fd545: API 업데이트

  - 본인인증 내역 다건 조회 API(`getIdentityVerifications`), 현금영수증 다건 조회 API(`getCashReceipts`) 추가
  - 플랫폼 파트너 연동 사업자 연동/연동 해제(단건·일괄) API 추가
  - 결제 완료 건에 `disputes`(분쟁 목록) 필드 추가
  - 본인인증 내역에 `version` 필드, 요청 고객 정보에 `birthYear`, `birthMonth`, `birthDay` 필드 추가
  - 현금영수증에 `statusUpdatedAt` 필드 추가
  - 플랫폼 주문 정산 금액에 `userDefinedFormulas`(사용자 정의 수식 결과) 추가
  - 본인인증 완료 고객 정보의 `birthDate`를 선택 필드로 변경
  - **[Breaking]** 플랫폼 업데이트의 `roundType`, `settlementFormula` 및 관련 타입 제거, `AmountExceededType`을 `PlatformAmountExceededType`으로 이름 변경

### Patch Changes

- 8f68742: 의존성 업데이트

## 0.12.0

### Minor Changes

- 15de65b: 분쟁 웹훅 타입 변경
- 15de65b: API 업데이트

  - 편의점 결제수단(`PaymentMethodConvenienceStore`, `PaymentMethodType.CONVENIENCE_STORE`) 추가
  - 결제 상품에 `link`(판매 링크) 필드 추가
  - `PaymentWebhookTrigger`에 `DISPUTE_CREATED`, `DISPUTE_RESOLVED` 추가
  - `PgProvider`에 `EXIMBAY_V2`, `EasyPayProvider`에 `PAYPAL`, `SMILEPAY`, `MIR`, `WECHAT`, `LINEPAY`, `KLARNA`, `GRABPAY`, `SHOPEEPAY`, `JKOPAY`, `PAYPAY` 추가

## 0.11.0

### Minor Changes

- b2494a8: 웹훅 타입 추가

## 0.10.0

### Minor Changes

- 8bee566: API 업데이트

  - 현금영수증 발급 시 `businessRegistrationNumber`(사업자등록번호), `paymentMethod`(결제 수단) 필드 추가

## 0.9.0

### Minor Changes

- b393159: API 업데이트

  - 결제 시도 내역 조회 API(`getPaymentTransactions`) 추가
  - 플랫폼 설정 조회/업데이트 API(`getPlatformSetting`, `updatePlatformSetting`) 및 사업자 조회 API(`getPlatformCompanyState`) 추가
  - 빌링키 삭제 시 `reason` 파라미터 추가
  - 결제 취소 시 `promotionDiscountRetainOption` 필드와 `NegativePromotionAdjustedCancelAmountError`, `PromotionDiscountRetainOptionShouldNotBeChangedError` 에러 추가
  - 결제 취소 내역에 `trigger`(취소 요청 경로), 결제 대기 건에 `transactionId`, 계좌이체 결제수단에 `accountNumber` 필드 추가
  - 플랫폼 파트너 연동 사업자 연결 상태 및 필터, `companyVerificationId` 입력, 관련 에러 추가
  - **[Breaking]** 카드 프로모션의 `discountType`, `minPaymentAmount`를 `discountPolicy`, `recoverOption`으로 대체하고 `RemainedAmountLessThanPromotionMinPaymentAmountError` 제거
  - **[Breaking]** `PlatformAccountStatus`의 `VERIFYING`, `EXPIRED`, `PlatformPartnerBusinessStatus`의 `VERIFY_FAILED`, `VERIFYING` 제거(`VERIFY_ERROR` 추가)
  - **[Breaking]** `PlatformTransferSheetField`의 `SETTLEMENT_SUPPLY_AMOUNT`, `SETTLEMENT_TAX_FREE_AMOUNT`, `TAXATION_TYPE`, `INCOME_TYPE`, `TAXATION_TYPE_OR_INCOME_TYPE`을 `PARTNER_` 접두 값으로 변경
- b393159: Webhook 모듈의 export 수정

### Patch Changes

- b393159: 의존성 업데이트

## 0.8.1

### Patch Changes

- 3580254: Webhook 타입에 data.storeId 추가
- dfa8f26: 의존성 업데이트

## 0.8.0

### Minor Changes

- 0853f05: WebhookTransactionConfirm 추가

## 0.7.1

### Patch Changes

- c6ccc2d: WebhookTransactionCancelPending을 WebhookTransactionCancelledCancelPending으로 변경

## 0.7.0

### Minor Changes

- 8ec15af: 전체 스키마 구조 변경
- 8ec15af: API 업데이트

  - 내부 변경

### Patch Changes

- a88c9a4: 의존성 업데이트

## 0.6.3

### Patch Changes

- 390f87b: PATCH 실패 수정

## 0.6.2

### Patch Changes

- 5714216: Webhook 타입 추가
- 5714216: #generated 경로 삭제

## 0.6.1

### Patch Changes

- 70e39a5: 의존성 업데이트
- 686cbe9: workflow 수정
- e30d7d7: Path Parameter에 URL Encoding 적용

## 0.6.0

### Minor Changes

- 7955a39: API 업데이트

  - **[Breaking]** 통계(analytics) API 및 B2B API 제거

### Patch Changes

- 8be240c: README 수정

## 0.5.0

### Minor Changes

- 97b9c9f: API 업데이트

  - B2B API 경로를 `/b2b-preview`에서 `/b2b`로 변경하고 세금계산서 발행 승인, 국세청 즉시 전송, 인증서 유효성 검증, 파일 업로드 URL 생성 API 추가
  - B2B API 전반에 `ForbiddenError` 추가
  - 결제 예약 시 `PaymentScheduleAlreadyExistsError` 에러 추가
  - **[Breaking]** 세금계산서 모델 재구성: 상태별 타입(`B2bTaxInvoiceIssued` 등)을 단일 `B2bTaxInvoice`로 통합, `taxType`→`taxationType` 등 필드 이름 변경, 품목 수량·단가를 `Decimal`로 변경, `B2bTaxInvoiceStatus` 값 변경
  - **[Breaking]** 연동 사업자·담당자 필드 이름 변경(`name`→`companyName`, `ceoName`→`representativeName`, `id`→`loginId` 등) 및 인증서 `issuerDn`/`subjectDn`을 `issuerName`/`subjectName`으로 변경

## 0.4.0

### Minor Changes

- dc93552: 의존성 최신화

### Patch Changes

- 3807981: jsr.io 배포

## 0.3.3-alpha.0

### Patch Changes

- 3807981: jsr.io 배포

## 0.3.2

### Patch Changes

- b8be829: jsr.io 누락 수정

## 0.3.1

### Patch Changes

- 8bc9980: import 오류 수정

## 0.3.0

### Minor Changes

- 44f02e9: API 생성 코드 재작성
- 67cf90d: Operation 정의 이동
- 3f9e1c6: API 스키마 변경

### Patch Changes

- aef9e86: jsr 배포 누락 수정
- aef9e86: Deploy to jsr.io
- aef9e86: 잘못된 schema 타입 import 수정
- aef9e86: 의존성 업데이트

## 0.3.0-alpha.0

### Minor Changes

- 44f02e9: API 생성 코드 재작성

## 0.2.2-alpha.1

### Patch Changes

- ff9dfd9: jsr 배포 누락 수정

## 0.2.2-alpha.0

### Patch Changes

- e9008d2: Deploy to jsr.io
- 69cfa0a: 잘못된 schema 타입 import 수정
- ce1f4d7: 의존성 업데이트

## 0.2.1

### Patch Changes

- 74d9abb: Use more general type for the header parameter

## 0.2.0

### Minor Changes

- 0779015: 서버 SDK REST API 래퍼 구현
- e115ff4: Webhook 관련 에러를 Errors 모듈로 병합

### Patch Changes

- a4e3438: schema.d.ts가 배포되도록 수정
- 24e8434: ApiClient가 undefined 값을 넘겨주는 버그 수정

## 0.2.0-alpha.2

### Minor Changes

- e115ff4: Webhook 관련 에러를 Errors 모듈로 병합

### Patch Changes

- a4e3438: schema.d.ts가 배포되도록 수정

## 0.2.0-alpha.1

### Patch Changes

- 24e8434: ApiClient가 undefined 값을 넘겨주는 버그 수정

## 0.2.0-alpha.0

### Minor Changes

- 0779015: 서버 SDK REST API 래퍼 구현

## 0.1.0

### Minor Changes

- ea1623f: 웹훅 검증 모듈 추가

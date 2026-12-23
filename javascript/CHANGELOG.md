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

### Patch Changes

- 2f9addb: 의존성 업데이트

## 0.15.0

### Minor Changes

- e23d70a: API 업데이트

### Patch Changes

- da25b4f: 의존성 업데이트

## 0.14.0

### Minor Changes

- 8086e4a: API 업데이트

### Patch Changes

- 79388f9: 의존성 업데이트

## 0.13.0

### Minor Changes

- 29fd545: additionalProperties가 Record 형식으로 처리되도록 수정
- 29fd545: API 업데이트

### Patch Changes

- 8f68742: 의존성 업데이트

## 0.12.0

### Minor Changes

- 15de65b: 분쟁 웹훅 타입 변경
- 15de65b: API 업데이트

## 0.11.0

### Minor Changes

- b2494a8: 웹훅 타입 추가

## 0.10.0

### Minor Changes

- 8bee566: API 업데이트

## 0.9.0

### Minor Changes

- b393159: API 업데이트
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

### Patch Changes

- 8be240c: README 수정

## 0.5.0

### Minor Changes

- 97b9c9f: API 업데이트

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

package io.portone.sdk.server.subscription.customer

import io.ktor.client.HttpClient
import io.ktor.client.call.body
import io.ktor.client.engine.okhttp.OkHttp
import io.ktor.client.plugins.HttpTimeout
import io.ktor.client.request.`get`
import io.ktor.client.request.accept
import io.ktor.client.request.headers
import io.ktor.client.request.patch
import io.ktor.client.request.post
import io.ktor.client.request.setBody
import io.ktor.http.ContentType
import io.ktor.http.HttpHeaders
import io.ktor.http.appendPathSegments
import io.ktor.http.contentType
import io.ktor.http.userAgent
import io.portone.sdk.server.USER_AGENT
import io.portone.sdk.server.appendApiPathSegments
import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.common.SubscriptionStatus
import io.portone.sdk.server.errors.CreateSubscriptionCustomerError
import io.portone.sdk.server.errors.CreateSubscriptionCustomerException
import io.portone.sdk.server.errors.DeleteSubscriptionCustomersError
import io.portone.sdk.server.errors.DeleteSubscriptionCustomersException
import io.portone.sdk.server.errors.ForbiddenError
import io.portone.sdk.server.errors.ForbiddenException
import io.portone.sdk.server.errors.GetSubscriptionCustomerError
import io.portone.sdk.server.errors.GetSubscriptionCustomerException
import io.portone.sdk.server.errors.GetSubscriptionCustomerInvoicesError
import io.portone.sdk.server.errors.GetSubscriptionCustomerInvoicesException
import io.portone.sdk.server.errors.GetSubscriptionCustomerSubscriptionsError
import io.portone.sdk.server.errors.GetSubscriptionCustomerSubscriptionsException
import io.portone.sdk.server.errors.GetSubscriptionCustomersError
import io.portone.sdk.server.errors.GetSubscriptionCustomersException
import io.portone.sdk.server.errors.InvalidRequestError
import io.portone.sdk.server.errors.InvalidRequestException
import io.portone.sdk.server.errors.MarkSubscriptionCustomersDormantError
import io.portone.sdk.server.errors.MarkSubscriptionCustomersDormantException
import io.portone.sdk.server.errors.ResumeSubscriptionCustomersError
import io.portone.sdk.server.errors.ResumeSubscriptionCustomersException
import io.portone.sdk.server.errors.RevokeSubscriptionCustomerPaymentMethodError
import io.portone.sdk.server.errors.RevokeSubscriptionCustomerPaymentMethodException
import io.portone.sdk.server.errors.SubscriptionAlreadyExistsError
import io.portone.sdk.server.errors.SubscriptionAlreadyExistsException
import io.portone.sdk.server.errors.SubscriptionBillingKeyAlreadyRegisteredError
import io.portone.sdk.server.errors.SubscriptionBillingKeyAlreadyRegisteredException
import io.portone.sdk.server.errors.SubscriptionBillingKeyHasSchedulesError
import io.portone.sdk.server.errors.SubscriptionBillingKeyHasSchedulesException
import io.portone.sdk.server.errors.SubscriptionBillingKeyModeMismatchError
import io.portone.sdk.server.errors.SubscriptionBillingKeyModeMismatchException
import io.portone.sdk.server.errors.SubscriptionBillingKeyNotFoundError
import io.portone.sdk.server.errors.SubscriptionBillingKeyNotFoundException
import io.portone.sdk.server.errors.SubscriptionBillingKeyRevokeFailedError
import io.portone.sdk.server.errors.SubscriptionBillingKeyRevokeFailedException
import io.portone.sdk.server.errors.SubscriptionCurrencyMismatchError
import io.portone.sdk.server.errors.SubscriptionCurrencyMismatchException
import io.portone.sdk.server.errors.SubscriptionCustomerAlreadyExistsError
import io.portone.sdk.server.errors.SubscriptionCustomerAlreadyExistsException
import io.portone.sdk.server.errors.SubscriptionCustomerEmailRequiredError
import io.portone.sdk.server.errors.SubscriptionCustomerEmailRequiredException
import io.portone.sdk.server.errors.SubscriptionCustomerHasNoBillingKeyError
import io.portone.sdk.server.errors.SubscriptionCustomerHasNoBillingKeyException
import io.portone.sdk.server.errors.SubscriptionCustomerNotFoundError
import io.portone.sdk.server.errors.SubscriptionCustomerNotFoundException
import io.portone.sdk.server.errors.SubscriptionDiscountAlreadyAppliedError
import io.portone.sdk.server.errors.SubscriptionDiscountAlreadyAppliedException
import io.portone.sdk.server.errors.SubscriptionDiscountArchivedError
import io.portone.sdk.server.errors.SubscriptionDiscountArchivedException
import io.portone.sdk.server.errors.SubscriptionDiscountCurrencyMismatchError
import io.portone.sdk.server.errors.SubscriptionDiscountCurrencyMismatchException
import io.portone.sdk.server.errors.SubscriptionDiscountNotFoundError
import io.portone.sdk.server.errors.SubscriptionDiscountNotFoundException
import io.portone.sdk.server.errors.SubscriptionDiscountProductsNotInSubscriptionError
import io.portone.sdk.server.errors.SubscriptionDiscountProductsNotInSubscriptionException
import io.portone.sdk.server.errors.SubscriptionDiscountRedeemByPassedError
import io.portone.sdk.server.errors.SubscriptionDiscountRedeemByPassedException
import io.portone.sdk.server.errors.SubscriptionIntervalMismatchError
import io.portone.sdk.server.errors.SubscriptionIntervalMismatchException
import io.portone.sdk.server.errors.SubscriptionProductArchivedError
import io.portone.sdk.server.errors.SubscriptionProductArchivedException
import io.portone.sdk.server.errors.SubscriptionProductBillingPausedError
import io.portone.sdk.server.errors.SubscriptionProductBillingPausedException
import io.portone.sdk.server.errors.SubscriptionProductNotFoundError
import io.portone.sdk.server.errors.SubscriptionProductNotFoundException
import io.portone.sdk.server.errors.UnauthorizedError
import io.portone.sdk.server.errors.UnauthorizedException
import io.portone.sdk.server.errors.UnknownException
import io.portone.sdk.server.errors.UpdateSubscriptionCustomerError
import io.portone.sdk.server.errors.UpdateSubscriptionCustomerException
import io.portone.sdk.server.subscription.customer.CreateSubscriptionCustomerBody
import io.portone.sdk.server.subscription.customer.CreateSubscriptionCustomerResponse
import io.portone.sdk.server.subscription.customer.DeleteSubscriptionCustomersBody
import io.portone.sdk.server.subscription.customer.DeleteSubscriptionCustomersResponse
import io.portone.sdk.server.subscription.customer.GetSubscriptionCustomerInvoicesBody
import io.portone.sdk.server.subscription.customer.GetSubscriptionCustomerInvoicesResponse
import io.portone.sdk.server.subscription.customer.GetSubscriptionCustomerResponse
import io.portone.sdk.server.subscription.customer.GetSubscriptionCustomerSubscriptionsBody
import io.portone.sdk.server.subscription.customer.GetSubscriptionCustomerSubscriptionsResponse
import io.portone.sdk.server.subscription.customer.GetSubscriptionCustomersBody
import io.portone.sdk.server.subscription.customer.GetSubscriptionCustomersResponse
import io.portone.sdk.server.subscription.customer.MarkSubscriptionCustomersDormantBody
import io.portone.sdk.server.subscription.customer.MarkSubscriptionCustomersDormantResponse
import io.portone.sdk.server.subscription.customer.ResumeSubscriptionCustomersBody
import io.portone.sdk.server.subscription.customer.ResumeSubscriptionCustomersResponse
import io.portone.sdk.server.subscription.customer.RevokeSubscriptionCustomerPaymentMethodBody
import io.portone.sdk.server.subscription.customer.RevokeSubscriptionCustomerPaymentMethodResponse
import io.portone.sdk.server.subscription.customer.SubscriptionCustomerCreateSubscriptionInput
import io.portone.sdk.server.subscription.customer.SubscriptionCustomerDeleteReason
import io.portone.sdk.server.subscription.customer.SubscriptionCustomerFilterInput
import io.portone.sdk.server.subscription.customer.UpdateSubscriptionCustomerBody
import io.portone.sdk.server.subscription.customer.UpdateSubscriptionCustomerResponse
import java.io.Closeable
import java.time.Instant
import java.util.concurrent.CompletableFuture
import kotlin.Array
import kotlin.String
import kotlinx.coroutines.GlobalScope
import kotlinx.coroutines.future.future
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json

/**
 * API Secret을 사용해 포트원 API 클라이언트를 생성합니다.
 *
 * @param apiSecret 포트원 API Secret입니다.
 * @param apiBase 포트원 REST API 주소입니다. 기본값은 `"https://api.portone.io"`입니다.
 * @param storeId 하위 상점에 대해 기능을 사용할 때 필요한 하위 상점의 ID입니다.
 */
public class CustomerClient(
  private val apiSecret: String,
  private val apiBase: String = "https://api.portone.io",
  private val storeId: String? = null,
): Closeable {
  private val client: HttpClient = HttpClient(OkHttp) {
    install(HttpTimeout) {
      requestTimeoutMillis = 60_000
      connectTimeoutMillis = 60_000
      socketTimeoutMillis = 60_000
    }
  }

  private val json: Json = Json { ignoreUnknownKeys = true }

  /**
   * 구독 고객 다건 조회
   *
   * 조건에 맞는 구독 고객 리스트를 생성 시각 역순으로 조회합니다. 삭제된 고객은 조회되지 않습니다. 결제 구분별 고객 수를 함께 반환합니다.
   *
   * @param page
   * 페이지 정보
   * @param metadata
   * 사용자 정의 데이터
   *
   * 입력한 key-value가 모두 일치하는 고객만 조회합니다.
   * @param filter
   * 조회 조건
   *
   * @throws GetSubscriptionCustomersException
   */
  @JvmName("getSubscriptionCustomersSuspend")
  public suspend fun getSubscriptionCustomers(
    page: PageInput,
    metadata: Map_String? = null,
    filter: SubscriptionCustomerFilterInput? = null,
  ): GetSubscriptionCustomersResponse {
    val requestBody = GetSubscriptionCustomersBody(
      storeId = storeId,
      page = page,
      metadata = metadata,
      filter = filter,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("customers")
        this.parameters.append("requestBody", json.encodeToString(requestBody))
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<GetSubscriptionCustomersError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionCustomersResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionCustomers")
  public fun getSubscriptionCustomersFuture(
    page: PageInput,
    metadata: Map_String? = null,
    filter: SubscriptionCustomerFilterInput? = null,
  ): CompletableFuture<GetSubscriptionCustomersResponse> = GlobalScope.future { getSubscriptionCustomers(page, metadata, filter) }


  /**
   * 구독 고객 등록
   *
   * 구독 고객을 등록합니다. 빌링키를 함께 보내면 결제수단까지 등록하고, 보내지 않으면 결제수단 없이 고객만 등록합니다. 이미 있는 고객이면 입력한 필드만 갱신하며, 새 고객만 등록하려면 createOnly를 사용합니다. 이미 빌링키가 있는 고객에 빌링키를 보내면 새 빌링키로 교체하며, 이전 빌링키는 해지하지 않습니다. 삭제된 고객의 아이디로는 다시 등록할 수 없습니다.
   *
   * @param id
   * 고객 아이디
   *
   * 미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신하고, createOnly가 true면 갱신하지 않고 실패합니다.
   * @param name
   * 고객명
   *
   * 신규 고객이면 필수입니다.
   * @param email
   * 이메일
   * @param phoneNumber
   * 휴대폰 번호
   * @param businessRegistrationNumber
   * 사업자등록번호
   * @param billingKey
   * 등록할 빌링키
   *
   * 해당 상점에서 발급된 카드·페이팔·간편결제 빌링키여야 합니다. 미입력 시 결제수단 없이 고객만 등록하며, 기존 고객이면 빌링키를 바꾸지 않습니다. 구독을 함께 만들려면 필수입니다.
   * @param metadata
   * 사용자 정의 데이터
   *
   * 입력한 값으로 전체를 교체합니다.
   * @param memo
   * 메모
   *
   * 고객사 내부 메모입니다.
   * @param subscription
   * 함께 만들 구독
   *
   * 입력하면 고객 등록과 구독 생성을 한 번에 처리합니다. 구독 생성이 실패하면 고객도 만들지 않습니다.
   * @param createOnly
   * 신규 등록 전용 여부
   *
   * true면 새 고객만 등록합니다. 입력한 아이디의 고객이 이미 있으면 갱신하지 않고 실패합니다. 미입력 시 false입니다.
   *
   * @throws CreateSubscriptionCustomerException
   */
  @JvmName("createSubscriptionCustomerSuspend")
  public suspend fun createSubscriptionCustomer(
    id: String? = null,
    name: String? = null,
    email: String? = null,
    phoneNumber: String? = null,
    businessRegistrationNumber: String? = null,
    billingKey: String? = null,
    metadata: Map_String? = null,
    memo: String? = null,
    subscription: SubscriptionCustomerCreateSubscriptionInput? = null,
    createOnly: Boolean? = null,
  ): CreateSubscriptionCustomerResponse {
    val requestBody = CreateSubscriptionCustomerBody(
      storeId = storeId,
      id = id,
      name = name,
      email = email,
      phoneNumber = phoneNumber,
      businessRegistrationNumber = businessRegistrationNumber,
      billingKey = billingKey,
      metadata = metadata,
      memo = memo,
      subscription = subscription,
      createOnly = createOnly,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("customers")
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.contentType(ContentType.Application.Json)
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
      this.setBody(json.encodeToString(requestBody))
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<CreateSubscriptionCustomerError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionAlreadyExistsError -> throw SubscriptionAlreadyExistsException(httpBodyDecoded)
        is SubscriptionBillingKeyAlreadyRegisteredError -> throw SubscriptionBillingKeyAlreadyRegisteredException(httpBodyDecoded)
        is SubscriptionBillingKeyModeMismatchError -> throw SubscriptionBillingKeyModeMismatchException(httpBodyDecoded)
        is SubscriptionBillingKeyNotFoundError -> throw SubscriptionBillingKeyNotFoundException(httpBodyDecoded)
        is SubscriptionCurrencyMismatchError -> throw SubscriptionCurrencyMismatchException(httpBodyDecoded)
        is SubscriptionCustomerAlreadyExistsError -> throw SubscriptionCustomerAlreadyExistsException(httpBodyDecoded)
        is SubscriptionCustomerEmailRequiredError -> throw SubscriptionCustomerEmailRequiredException(httpBodyDecoded)
        is SubscriptionCustomerHasNoBillingKeyError -> throw SubscriptionCustomerHasNoBillingKeyException(httpBodyDecoded)
        is SubscriptionCustomerNotFoundError -> throw SubscriptionCustomerNotFoundException(httpBodyDecoded)
        is SubscriptionDiscountAlreadyAppliedError -> throw SubscriptionDiscountAlreadyAppliedException(httpBodyDecoded)
        is SubscriptionDiscountArchivedError -> throw SubscriptionDiscountArchivedException(httpBodyDecoded)
        is SubscriptionDiscountCurrencyMismatchError -> throw SubscriptionDiscountCurrencyMismatchException(httpBodyDecoded)
        is SubscriptionDiscountNotFoundError -> throw SubscriptionDiscountNotFoundException(httpBodyDecoded)
        is SubscriptionDiscountProductsNotInSubscriptionError -> throw SubscriptionDiscountProductsNotInSubscriptionException(httpBodyDecoded)
        is SubscriptionDiscountRedeemByPassedError -> throw SubscriptionDiscountRedeemByPassedException(httpBodyDecoded)
        is SubscriptionIntervalMismatchError -> throw SubscriptionIntervalMismatchException(httpBodyDecoded)
        is SubscriptionProductArchivedError -> throw SubscriptionProductArchivedException(httpBodyDecoded)
        is SubscriptionProductBillingPausedError -> throw SubscriptionProductBillingPausedException(httpBodyDecoded)
        is SubscriptionProductNotFoundError -> throw SubscriptionProductNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<CreateSubscriptionCustomerResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("createSubscriptionCustomer")
  public fun createSubscriptionCustomerFuture(
    id: String? = null,
    name: String? = null,
    email: String? = null,
    phoneNumber: String? = null,
    businessRegistrationNumber: String? = null,
    billingKey: String? = null,
    metadata: Map_String? = null,
    memo: String? = null,
    subscription: SubscriptionCustomerCreateSubscriptionInput? = null,
    createOnly: Boolean? = null,
  ): CompletableFuture<CreateSubscriptionCustomerResponse> = GlobalScope.future { createSubscriptionCustomer(id, name, email, phoneNumber, businessRegistrationNumber, billingKey, metadata, memo, subscription, createOnly) }


  /**
   * 구독 고객 일괄 삭제
   *
   * 고른 고객을 한 번에 삭제합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 되돌릴 수 없습니다. 고객의 끝나지 않은 구독을 모두 해지하고, 등록된 빌링키를 해지한 뒤 고객을 삭제하며, 삭제하면서 고객의 개인정보(이름·이메일·휴대폰 번호·사업자등록번호·메모·사용자 정의 데이터·결제수단 정보)를 지웁니다. 인보이스가 하나라도 있는 고객은 삭제하지 않고 구독과 빌링키도 그대로 둡니다. 빌링키 해지가 실패한 고객은 삭제하지 않으며(구독은 이미 해지된 상태로 남습니다), 다시 요청하면 처음 고른 삭제 사유로 이어서 처리합니다. 삭제된 고객은 조회되지 않고 그 아이디로 다시 등록할 수 없습니다. 구독 기록은 고객 아이디로만 남습니다. 이미 삭제된 고객은 그대로 성공으로 처리합니다.
   *
   * @param customerIds
   * 고객 아이디 리스트
   *
   * 최대 100건이며 겹치면 안 됩니다.
   * @param reason
   * 삭제 사유
   *
   * 고른 고객 모두에 똑같이 기록합니다.
   * @param reasonDetail
   * 상세 사유
   *
   * 삭제 사유가 기타일 때만 입력할 수 있으며 500자까지입니다. 저장하지 않고 빌링키 해지 사유로 결제사에만 전달합니다.
   *
   * @throws DeleteSubscriptionCustomersException
   */
  @JvmName("deleteSubscriptionCustomersSuspend")
  public suspend fun deleteSubscriptionCustomers(
    customerIds: List<String>,
    reason: SubscriptionCustomerDeleteReason,
    reasonDetail: String? = null,
  ): DeleteSubscriptionCustomersResponse {
    val requestBody = DeleteSubscriptionCustomersBody(
      storeId = storeId,
      customerIds = customerIds,
      reason = reason,
      reasonDetail = reasonDetail,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("customers", "delete")
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.contentType(ContentType.Application.Json)
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
      this.setBody(json.encodeToString(requestBody))
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<DeleteSubscriptionCustomersError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<DeleteSubscriptionCustomersResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("deleteSubscriptionCustomers")
  public fun deleteSubscriptionCustomersFuture(
    customerIds: List<String>,
    reason: SubscriptionCustomerDeleteReason,
    reasonDetail: String? = null,
  ): CompletableFuture<DeleteSubscriptionCustomersResponse> = GlobalScope.future { deleteSubscriptionCustomers(customerIds, reason, reasonDetail) }


  /**
   * 구독 고객 일괄 휴면 전환
   *
   * 고른 고객을 한 번에 휴면으로 전환합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 휴면 고객의 구독은 결제일이 와도 새 인보이스를 만들지 않습니다. 이미 만들어진 인보이스와 수동 청구·재시도는 막지 않습니다. 이미 휴면인 고객은 그대로 성공으로 처리합니다. 처리하지 못한 건은 사유를 담고 나머지는 진행합니다.
   *
   * @param customerIds
   * 고객 아이디 리스트
   *
   * 최대 100건이며 겹치면 안 됩니다.
   *
   * @throws MarkSubscriptionCustomersDormantException
   */
  @JvmName("markSubscriptionCustomersDormantSuspend")
  public suspend fun markSubscriptionCustomersDormant(
    customerIds: List<String>,
  ): MarkSubscriptionCustomersDormantResponse {
    val requestBody = MarkSubscriptionCustomersDormantBody(
      storeId = storeId,
      customerIds = customerIds,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("customers", "mark-dormant")
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.contentType(ContentType.Application.Json)
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
      this.setBody(json.encodeToString(requestBody))
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<MarkSubscriptionCustomersDormantError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<MarkSubscriptionCustomersDormantResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("markSubscriptionCustomersDormant")
  public fun markSubscriptionCustomersDormantFuture(
    customerIds: List<String>,
  ): CompletableFuture<MarkSubscriptionCustomersDormantResponse> = GlobalScope.future { markSubscriptionCustomersDormant(customerIds) }


  /**
   * 구독 고객 일괄 재개
   *
   * 고른 휴면 고객을 한 번에 재개합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 재개해도 곧바로 결제하지 않으며, 휴면 동안 지난 회차는 청구하지 않고 다음 청구일부터 청구합니다. 이미 활성인 고객은 그대로 성공으로 처리합니다. 처리하지 못한 건은 사유를 담고 나머지는 진행합니다.
   *
   * @param customerIds
   * 고객 아이디 리스트
   *
   * 최대 100건이며 겹치면 안 됩니다.
   *
   * @throws ResumeSubscriptionCustomersException
   */
  @JvmName("resumeSubscriptionCustomersSuspend")
  public suspend fun resumeSubscriptionCustomers(
    customerIds: List<String>,
  ): ResumeSubscriptionCustomersResponse {
    val requestBody = ResumeSubscriptionCustomersBody(
      storeId = storeId,
      customerIds = customerIds,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("customers", "resume")
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.contentType(ContentType.Application.Json)
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
      this.setBody(json.encodeToString(requestBody))
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<ResumeSubscriptionCustomersError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ResumeSubscriptionCustomersResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("resumeSubscriptionCustomers")
  public fun resumeSubscriptionCustomersFuture(
    customerIds: List<String>,
  ): CompletableFuture<ResumeSubscriptionCustomersResponse> = GlobalScope.future { resumeSubscriptionCustomers(customerIds) }


  /**
   * 구독 고객 조회
   *
   * 주어진 아이디로 구독 고객을 조회합니다.
   *
   * @param customerId
   * 고객 아이디
   *
   * @throws GetSubscriptionCustomerException
   */
  @JvmName("getSubscriptionCustomerSuspend")
  public suspend fun getSubscriptionCustomer(
    customerId: String,
  ): GetSubscriptionCustomerResponse {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("customers", customerId.toString())
        if (storeId != null) this.parameters.append("storeId", storeId.toString())
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<GetSubscriptionCustomerError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionCustomerNotFoundError -> throw SubscriptionCustomerNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionCustomerResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionCustomer")
  public fun getSubscriptionCustomerFuture(
    customerId: String,
  ): CompletableFuture<GetSubscriptionCustomerResponse> = GlobalScope.future { getSubscriptionCustomer(customerId) }


  /**
   * 구독 고객 정보 수정
   *
   * 구독 고객의 정보를 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 아이디와 빌링키는 바꿀 수 없습니다.
   *
   * @param customerId
   * 고객 아이디
   * @param name
   * 고객명
   *
   * null을 보내도 무시됩니다.
   * @param email
   * 이메일
   *
   * 변경은 다음 인보이스 메일부터 반영됩니다. null을 보내면 지웁니다.
   * @param phoneNumber
   * 휴대폰 번호
   *
   * null을 보내면 지웁니다.
   * @param businessRegistrationNumber
   * 사업자등록번호
   *
   * null을 보내면 지웁니다.
   * @param metadata
   * 사용자 정의 데이터
   *
   * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
   * @param memo
   * 메모
   *
   * 고객사 내부 메모입니다. null을 보내면 지웁니다.
   *
   * @throws UpdateSubscriptionCustomerException
   */
  @JvmName("updateSubscriptionCustomerSuspend")
  public suspend fun updateSubscriptionCustomer(
    customerId: String,
    name: String? = null,
    email: String? = null,
    phoneNumber: String? = null,
    businessRegistrationNumber: String? = null,
    metadata: Map_String? = null,
    memo: String? = null,
  ): UpdateSubscriptionCustomerResponse {
    val requestBody = UpdateSubscriptionCustomerBody(
      storeId = storeId,
      name = name,
      email = email,
      phoneNumber = phoneNumber,
      businessRegistrationNumber = businessRegistrationNumber,
      metadata = metadata,
      memo = memo,
    )
    val httpResponse = client.patch(apiBase) {
      url {
        this.appendApiPathSegments("customers", customerId.toString())
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.contentType(ContentType.Application.Json)
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
      this.setBody(json.encodeToString(requestBody))
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<UpdateSubscriptionCustomerError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionCustomerEmailRequiredError -> throw SubscriptionCustomerEmailRequiredException(httpBodyDecoded)
        is SubscriptionCustomerNotFoundError -> throw SubscriptionCustomerNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<UpdateSubscriptionCustomerResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("updateSubscriptionCustomer")
  public fun updateSubscriptionCustomerFuture(
    customerId: String,
    name: String? = null,
    email: String? = null,
    phoneNumber: String? = null,
    businessRegistrationNumber: String? = null,
    metadata: Map_String? = null,
    memo: String? = null,
  ): CompletableFuture<UpdateSubscriptionCustomerResponse> = GlobalScope.future { updateSubscriptionCustomer(customerId, name, email, phoneNumber, businessRegistrationNumber, metadata, memo) }


  /**
   * 고객의 인보이스 다건 조회
   *
   * 한 고객의 모든 구독 인보이스를 청구 일시 역순으로 조회합니다.
   *
   * @param customerId
   * 고객 아이디
   * @param page
   * 페이지 정보
   * @param from
   * 조회 시작 일시
   *
   * 청구 일시 기준입니다. 미입력 시 90일 전입니다.
   * @param to
   * 조회 종료 일시
   *
   * 청구 일시 기준입니다. 미입력 시 현재입니다.
   *
   * @throws GetSubscriptionCustomerInvoicesException
   */
  @JvmName("getSubscriptionCustomerInvoicesSuspend")
  public suspend fun getSubscriptionCustomerInvoices(
    customerId: String,
    page: PageInput,
    from: Instant? = null,
    to: Instant? = null,
  ): GetSubscriptionCustomerInvoicesResponse {
    val requestBody = GetSubscriptionCustomerInvoicesBody(
      storeId = storeId,
      page = page,
      from = from,
      to = to,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("customers", customerId.toString(), "invoices")
        this.parameters.append("requestBody", json.encodeToString(requestBody))
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<GetSubscriptionCustomerInvoicesError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionCustomerNotFoundError -> throw SubscriptionCustomerNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionCustomerInvoicesResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionCustomerInvoices")
  public fun getSubscriptionCustomerInvoicesFuture(
    customerId: String,
    page: PageInput,
    from: Instant? = null,
    to: Instant? = null,
  ): CompletableFuture<GetSubscriptionCustomerInvoicesResponse> = GlobalScope.future { getSubscriptionCustomerInvoices(customerId, page, from, to) }


  /**
   * 구독 고객 결제수단 해지
   *
   * 고객의 현재 빌링키를 해지합니다. 구독은 유지되지만 빌링키가 없는 동안에는 청구일이 와도 인보이스를 만들지 않습니다. 빌링키를 다시 등록하면 지난 회차는 청구하지 않고 다음 청구일부터 청구합니다.
   *
   * @param customerId
   * 고객 아이디
   * @param reason
   * 해지 사유
   *
   * 일부 결제사가 필수로 요구하므로 채워 보내는 것을 권장합니다.
   *
   * @throws RevokeSubscriptionCustomerPaymentMethodException
   */
  @JvmName("revokeSubscriptionCustomerPaymentMethodSuspend")
  public suspend fun revokeSubscriptionCustomerPaymentMethod(
    customerId: String,
    reason: String? = null,
  ): RevokeSubscriptionCustomerPaymentMethodResponse {
    val requestBody = RevokeSubscriptionCustomerPaymentMethodBody(
      storeId = storeId,
      reason = reason,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("customers", customerId.toString(), "payment-method", "revoke")
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.contentType(ContentType.Application.Json)
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
      this.setBody(json.encodeToString(requestBody))
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<RevokeSubscriptionCustomerPaymentMethodError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionBillingKeyHasSchedulesError -> throw SubscriptionBillingKeyHasSchedulesException(httpBodyDecoded)
        is SubscriptionBillingKeyRevokeFailedError -> throw SubscriptionBillingKeyRevokeFailedException(httpBodyDecoded)
        is SubscriptionCustomerNotFoundError -> throw SubscriptionCustomerNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<RevokeSubscriptionCustomerPaymentMethodResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("revokeSubscriptionCustomerPaymentMethod")
  public fun revokeSubscriptionCustomerPaymentMethodFuture(
    customerId: String,
    reason: String? = null,
  ): CompletableFuture<RevokeSubscriptionCustomerPaymentMethodResponse> = GlobalScope.future { revokeSubscriptionCustomerPaymentMethod(customerId, reason) }


  /**
   * 고객의 구독 다건 조회
   *
   * 한 고객의 구독을 생성일 역순으로 조회합니다.
   *
   * @param customerId
   * 고객 아이디
   * @param page
   * 페이지 정보
   * @param status
   * 구독 상태
   *
   * @throws GetSubscriptionCustomerSubscriptionsException
   */
  @JvmName("getSubscriptionCustomerSubscriptionsSuspend")
  public suspend fun getSubscriptionCustomerSubscriptions(
    customerId: String,
    page: PageInput,
    status: SubscriptionStatus? = null,
  ): GetSubscriptionCustomerSubscriptionsResponse {
    val requestBody = GetSubscriptionCustomerSubscriptionsBody(
      storeId = storeId,
      page = page,
      status = status,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("customers", customerId.toString(), "subscriptions")
        this.parameters.append("requestBody", json.encodeToString(requestBody))
      }
      headers {
        this.append(HttpHeaders.Authorization, "PortOne $apiSecret")
      }
      this.accept(ContentType.Application.Json)
      this.userAgent(USER_AGENT)
    }
    if (httpResponse.status.value !in 200..299) {
      val httpBody = httpResponse.body<String>()
      val httpBodyDecoded = try {
        json.decodeFromString<GetSubscriptionCustomerSubscriptionsError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionCustomerNotFoundError -> throw SubscriptionCustomerNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionCustomerSubscriptionsResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionCustomerSubscriptions")
  public fun getSubscriptionCustomerSubscriptionsFuture(
    customerId: String,
    page: PageInput,
    status: SubscriptionStatus? = null,
  ): CompletableFuture<GetSubscriptionCustomerSubscriptionsResponse> = GlobalScope.future { getSubscriptionCustomerSubscriptions(customerId, page, status) }

  override fun close() {
    client.close()
  }
}

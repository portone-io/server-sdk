package io.portone.sdk.server.subscription

import io.ktor.client.HttpClient
import io.ktor.client.call.body
import io.ktor.client.engine.okhttp.OkHttp
import io.ktor.client.plugins.HttpTimeout
import io.ktor.client.request.`get`
import io.ktor.client.request.accept
import io.ktor.client.request.delete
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
import io.portone.sdk.server.common.SortOrder
import io.portone.sdk.server.common.SubscriptionDiscountApplication
import io.portone.sdk.server.common.SubscriptionDiscountAppliesTo
import io.portone.sdk.server.common.SubscriptionDiscountDuration
import io.portone.sdk.server.common.SubscriptionIntervalUnit
import io.portone.sdk.server.common.SubscriptionInvoiceEmailLocale
import io.portone.sdk.server.common.SubscriptionItem
import io.portone.sdk.server.common.SubscriptionPaymentOptions
import io.portone.sdk.server.common.SubscriptionStatus
import io.portone.sdk.server.errors.AddSubscriptionDiscountError
import io.portone.sdk.server.errors.AddSubscriptionDiscountException
import io.portone.sdk.server.errors.CancelSubscriptionError
import io.portone.sdk.server.errors.CancelSubscriptionException
import io.portone.sdk.server.errors.ChargeTestSubscriptionError
import io.portone.sdk.server.errors.ChargeTestSubscriptionException
import io.portone.sdk.server.errors.CreateSubscriptionError
import io.portone.sdk.server.errors.CreateSubscriptionException
import io.portone.sdk.server.errors.ForbiddenError
import io.portone.sdk.server.errors.ForbiddenException
import io.portone.sdk.server.errors.GetSubscriptionDiscountUsagesError
import io.portone.sdk.server.errors.GetSubscriptionDiscountUsagesException
import io.portone.sdk.server.errors.GetSubscriptionError
import io.portone.sdk.server.errors.GetSubscriptionException
import io.portone.sdk.server.errors.GetSubscriptionInvoicesError
import io.portone.sdk.server.errors.GetSubscriptionInvoicesException
import io.portone.sdk.server.errors.GetSubscriptionStatsError
import io.portone.sdk.server.errors.GetSubscriptionStatsException
import io.portone.sdk.server.errors.GetSubscriptionsError
import io.portone.sdk.server.errors.GetSubscriptionsException
import io.portone.sdk.server.errors.InvalidRequestError
import io.portone.sdk.server.errors.InvalidRequestException
import io.portone.sdk.server.errors.PauseSubscriptionError
import io.portone.sdk.server.errors.PauseSubscriptionException
import io.portone.sdk.server.errors.PreRegisterSubscriptionError
import io.portone.sdk.server.errors.PreRegisterSubscriptionException
import io.portone.sdk.server.errors.PreviewSubscriptionInvoiceError
import io.portone.sdk.server.errors.PreviewSubscriptionInvoiceException
import io.portone.sdk.server.errors.RemoveSubscriptionDiscountError
import io.portone.sdk.server.errors.RemoveSubscriptionDiscountException
import io.portone.sdk.server.errors.ResumeSubscriptionError
import io.portone.sdk.server.errors.ResumeSubscriptionException
import io.portone.sdk.server.errors.SubscriptionAlreadyExistsError
import io.portone.sdk.server.errors.SubscriptionAlreadyExistsException
import io.portone.sdk.server.errors.SubscriptionCurrencyMismatchError
import io.portone.sdk.server.errors.SubscriptionCurrencyMismatchException
import io.portone.sdk.server.errors.SubscriptionCustomerEmailRequiredError
import io.portone.sdk.server.errors.SubscriptionCustomerEmailRequiredException
import io.portone.sdk.server.errors.SubscriptionCustomerHasNoBillingKeyError
import io.portone.sdk.server.errors.SubscriptionCustomerHasNoBillingKeyException
import io.portone.sdk.server.errors.SubscriptionCustomerNotFoundError
import io.portone.sdk.server.errors.SubscriptionCustomerNotFoundException
import io.portone.sdk.server.errors.SubscriptionCustomerNotInTestModeError
import io.portone.sdk.server.errors.SubscriptionCustomerNotInTestModeException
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
import io.portone.sdk.server.errors.SubscriptionNotFoundError
import io.portone.sdk.server.errors.SubscriptionNotFoundException
import io.portone.sdk.server.errors.SubscriptionOneTimeProductNotAddableError
import io.portone.sdk.server.errors.SubscriptionOneTimeProductNotAddableException
import io.portone.sdk.server.errors.SubscriptionProductArchivedError
import io.portone.sdk.server.errors.SubscriptionProductArchivedException
import io.portone.sdk.server.errors.SubscriptionProductBillingPausedError
import io.portone.sdk.server.errors.SubscriptionProductBillingPausedException
import io.portone.sdk.server.errors.SubscriptionProductNotFoundError
import io.portone.sdk.server.errors.SubscriptionProductNotFoundException
import io.portone.sdk.server.errors.SubscriptionStatusNotAllowedError
import io.portone.sdk.server.errors.SubscriptionStatusNotAllowedException
import io.portone.sdk.server.errors.UnauthorizedError
import io.portone.sdk.server.errors.UnauthorizedException
import io.portone.sdk.server.errors.UnknownException
import io.portone.sdk.server.errors.UpdateSubscriptionError
import io.portone.sdk.server.errors.UpdateSubscriptionException
import io.portone.sdk.server.subscription.AddSubscriptionDiscountBody
import io.portone.sdk.server.subscription.AddSubscriptionDiscountResponse
import io.portone.sdk.server.subscription.CancelSubscriptionResponse
import io.portone.sdk.server.subscription.ChargeTestSubscriptionBody
import io.portone.sdk.server.subscription.ChargeTestSubscriptionResponse
import io.portone.sdk.server.subscription.CreateSubscriptionBody
import io.portone.sdk.server.subscription.CreateSubscriptionResponse
import io.portone.sdk.server.subscription.GetSubscriptionDiscountUsagesResponse
import io.portone.sdk.server.subscription.GetSubscriptionInvoicesBody
import io.portone.sdk.server.subscription.GetSubscriptionInvoicesResponse
import io.portone.sdk.server.subscription.GetSubscriptionResponse
import io.portone.sdk.server.subscription.GetSubscriptionStatsBody
import io.portone.sdk.server.subscription.GetSubscriptionStatsResponse
import io.portone.sdk.server.subscription.GetSubscriptionsBody
import io.portone.sdk.server.subscription.GetSubscriptionsResponse
import io.portone.sdk.server.subscription.PauseSubscriptionResponse
import io.portone.sdk.server.subscription.PreRegisterSubscriptionBody
import io.portone.sdk.server.subscription.PreRegisterSubscriptionResponse
import io.portone.sdk.server.subscription.PreviewSubscriptionInvoiceResponse
import io.portone.sdk.server.subscription.RemoveSubscriptionDiscountBody
import io.portone.sdk.server.subscription.RemoveSubscriptionDiscountResponse
import io.portone.sdk.server.subscription.ResumeSubscriptionResponse
import io.portone.sdk.server.subscription.SubscriptionLatestInvoiceStatusFilter
import io.portone.sdk.server.subscription.SubscriptionPreRegisterCustomerInput
import io.portone.sdk.server.subscription.SubscriptionSortBy
import io.portone.sdk.server.subscription.UpdateSubscriptionBody
import io.portone.sdk.server.subscription.UpdateSubscriptionBodyPaymentOptions
import io.portone.sdk.server.subscription.UpdateSubscriptionResponse
import io.portone.sdk.server.subscription.customer.CustomerClient
import io.portone.sdk.server.subscription.discount.DiscountClient
import io.portone.sdk.server.subscription.invoice.InvoiceClient
import io.portone.sdk.server.subscription.invoiceemailtemplate.InvoiceEmailTemplateClient
import io.portone.sdk.server.subscription.product.ProductClient
import java.io.Closeable
import java.time.Instant
import java.util.concurrent.CompletableFuture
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
public class SubscriptionClient(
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
   * 구독 다건 조회
   *
   * 조건에 맞는 구독 리스트를 조회합니다.
   *
   * @param page
   * 페이지 정보
   * @param status
   * 구독 상태
   *
   * 구독 상태 리스트와 함께 입력할 수 없습니다.
   * @param customerId
   * 고객 아이디
   * @param metadata
   * 사용자 정의 데이터
   *
   * 입력한 key-value가 모두 일치하는 구독만 조회합니다.
   * @param statuses
   * 구독 상태 리스트
   *
   * 미입력 시 모든 상태를 조회합니다. 구독 상태와 함께 입력할 수 없습니다.
   * @param intervalUnits
   * 청구 주기 단위 리스트
   *
   * 미입력 시 모든 청구 주기를 조회합니다. 청구 주기가 없는 구독은 이 조건을 입력하면 조회되지 않습니다.
   * @param latestInvoiceStatuses
   * 마지막 인보이스 상태 리스트
   *
   * 미입력 시 마지막 인보이스 상태와 관계없이 조회합니다.
   * @param sortBy
   * 정렬 기준
   *
   * 미입력 시 생성 일시입니다. 값이 없는 구독은 정렬 방향과 관계없이 맨 뒤에 오고, 값이 같은 구독은 생성 일시 내림차순으로 정렬합니다.
   * @param sortOrder
   * 정렬 방향
   *
   * 미입력 시 내림차순입니다.
   *
   * @throws GetSubscriptionsException
   */
  @JvmName("getSubscriptionsSuspend")
  public suspend fun getSubscriptions(
    page: PageInput,
    status: SubscriptionStatus? = null,
    customerId: String? = null,
    metadata: Map_String? = null,
    statuses: List<SubscriptionStatus>? = null,
    intervalUnits: List<SubscriptionIntervalUnit>? = null,
    latestInvoiceStatuses: List<SubscriptionLatestInvoiceStatusFilter>? = null,
    sortBy: SubscriptionSortBy? = null,
    sortOrder: SortOrder? = null,
  ): GetSubscriptionsResponse {
    val requestBody = GetSubscriptionsBody(
      storeId = storeId,
      page = page,
      status = status,
      customerId = customerId,
      metadata = metadata,
      statuses = statuses,
      intervalUnits = intervalUnits,
      latestInvoiceStatuses = latestInvoiceStatuses,
      sortBy = sortBy,
      sortOrder = sortOrder,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("subscriptions")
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
        json.decodeFromString<GetSubscriptionsError.Recognized>(httpBody)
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
      json.decodeFromString<GetSubscriptionsResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptions")
  public fun getSubscriptionsFuture(
    page: PageInput,
    status: SubscriptionStatus? = null,
    customerId: String? = null,
    metadata: Map_String? = null,
    statuses: List<SubscriptionStatus>? = null,
    intervalUnits: List<SubscriptionIntervalUnit>? = null,
    latestInvoiceStatuses: List<SubscriptionLatestInvoiceStatusFilter>? = null,
    sortBy: SubscriptionSortBy? = null,
    sortOrder: SortOrder? = null,
  ): CompletableFuture<GetSubscriptionsResponse> = GlobalScope.future { getSubscriptions(page, status, customerId, metadata, statuses, intervalUnits, latestInvoiceStatuses, sortBy, sortOrder) }


  /**
   * 구독 생성
   *
   * 이미 등록된 고객에게 구독을 추가합니다. 청구 시작일이 오늘이면 첫 인보이스를 즉시 결제합니다.
   *
   * @param id
   * 구독 아이디
   *
   * 미입력 시 자동 생성됩니다.
   * @param customerId
   * 고객 아이디
   * @param items
   * 구독 항목
   *
   * 정기 과금 상품이 하나 이상 있어야 합니다.
   * @param discounts
   * 붙일 할인
   *
   * 할인마다 적용 범위와 지속 방식을 정합니다.
   * @param billStartDate
   * 청구 시작일
   *
   * 미입력 시 오늘입니다. 지난 날짜는 입력할 수 없습니다.
   * (yyyy-MM-dd)
   * @param endDate
   * 구독 종료일
   *
   * 구독이 끝나는 날로, 청구 시작일보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. 미입력 시 무기한입니다.
   * (yyyy-MM-dd)
   * @param sendInvoiceEmail
   * 인보이스 메일 발송 여부
   *
   * 미입력 시 고객 이메일이 있으면 발송합니다.
   * @param metadata
   * 사용자 정의 데이터
   * @param paymentOptions
   * 결제 옵션
   *
   * 매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
   * @param memo
   * 메모
   *
   * 고객사 내부 메모입니다.
   * @param invoiceEmailLocale
   * 인보이스 메일 언어
   *
   * 결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.
   *
   * @throws CreateSubscriptionException
   */
  @JvmName("createSubscriptionSuspend")
  public suspend fun createSubscription(
    id: String? = null,
    customerId: String,
    items: List<SubscriptionItem>,
    discounts: List<SubscriptionDiscountApplication>? = null,
    billStartDate: String? = null,
    endDate: String? = null,
    sendInvoiceEmail: Boolean? = null,
    metadata: Map_String? = null,
    paymentOptions: SubscriptionPaymentOptions? = null,
    memo: String? = null,
    invoiceEmailLocale: SubscriptionInvoiceEmailLocale? = null,
  ): CreateSubscriptionResponse {
    val requestBody = CreateSubscriptionBody(
      storeId = storeId,
      id = id,
      customerId = customerId,
      items = items,
      discounts = discounts,
      billStartDate = billStartDate,
      endDate = endDate,
      sendInvoiceEmail = sendInvoiceEmail,
      metadata = metadata,
      paymentOptions = paymentOptions,
      memo = memo,
      invoiceEmailLocale = invoiceEmailLocale,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("subscriptions")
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
        json.decodeFromString<CreateSubscriptionError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionAlreadyExistsError -> throw SubscriptionAlreadyExistsException(httpBodyDecoded)
        is SubscriptionCurrencyMismatchError -> throw SubscriptionCurrencyMismatchException(httpBodyDecoded)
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
      json.decodeFromString<CreateSubscriptionResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("createSubscription")
  public fun createSubscriptionFuture(
    id: String? = null,
    customerId: String,
    items: List<SubscriptionItem>,
    discounts: List<SubscriptionDiscountApplication>? = null,
    billStartDate: String? = null,
    endDate: String? = null,
    sendInvoiceEmail: Boolean? = null,
    metadata: Map_String? = null,
    paymentOptions: SubscriptionPaymentOptions? = null,
    memo: String? = null,
    invoiceEmailLocale: SubscriptionInvoiceEmailLocale? = null,
  ): CompletableFuture<CreateSubscriptionResponse> = GlobalScope.future { createSubscription(id, customerId, items, discounts, billStartDate, endDate, sendInvoiceEmail, metadata, paymentOptions, memo, invoiceEmailLocale) }


  /**
   * 구독 집계 조회
   *
   * 목록과 같은 조건으로 구독의 상태별 건수를 집계합니다. 상태별로 세므로 상태 조건은 받지 않습니다.
   *
   * @param customerId
   * 고객 아이디
   * @param metadata
   * 사용자 정의 데이터
   *
   * 입력한 key-value가 모두 일치하는 구독만 셉니다.
   * @param intervalUnits
   * 청구 주기 단위 리스트
   *
   * 미입력 시 모든 청구 주기를 셉니다. 청구 주기가 없는 구독은 이 조건을 입력하면 세지 않습니다.
   * @param latestInvoiceStatuses
   * 마지막 인보이스 상태 리스트
   *
   * 미입력 시 마지막 인보이스 상태와 관계없이 셉니다.
   *
   * @throws GetSubscriptionStatsException
   */
  @JvmName("getSubscriptionStatsSuspend")
  public suspend fun getSubscriptionStats(
    customerId: String? = null,
    metadata: Map_String? = null,
    intervalUnits: List<SubscriptionIntervalUnit>? = null,
    latestInvoiceStatuses: List<SubscriptionLatestInvoiceStatusFilter>? = null,
  ): GetSubscriptionStatsResponse {
    val requestBody = GetSubscriptionStatsBody(
      storeId = storeId,
      customerId = customerId,
      metadata = metadata,
      intervalUnits = intervalUnits,
      latestInvoiceStatuses = latestInvoiceStatuses,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("subscriptions-stats")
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
        json.decodeFromString<GetSubscriptionStatsError.Recognized>(httpBody)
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
      json.decodeFromString<GetSubscriptionStatsResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionStats")
  public fun getSubscriptionStatsFuture(
    customerId: String? = null,
    metadata: Map_String? = null,
    intervalUnits: List<SubscriptionIntervalUnit>? = null,
    latestInvoiceStatuses: List<SubscriptionLatestInvoiceStatusFilter>? = null,
  ): CompletableFuture<GetSubscriptionStatsResponse> = GlobalScope.future { getSubscriptionStats(customerId, metadata, intervalUnits, latestInvoiceStatuses) }


  /**
   * 구독 사전 등록
   *
   * 결제수단 없이 구독을 미리 만듭니다. 구독 등록 SDK로 결제수단이 등록되면 그 시점에 구독이 시작되고 첫 회차를 결제합니다. 그 전까지 구독은 INCOMPLETE 상태이며 시작일이 없습니다. 고객이 없으면 함께 만들고, 있으면 입력한 필드만 갱신합니다.
   *
   * @param id
   * 구독 아이디
   *
   * 미입력 시 자동 생성됩니다.
   * @param customer
   * 구독 고객
   * @param items
   * 구독 항목
   *
   * 정기 과금 상품이 하나 이상 있어야 합니다.
   * @param discounts
   * 붙일 할인
   *
   * 할인마다 적용 범위와 지속 방식을 정합니다.
   * @param endDate
   * 구독 종료일
   *
   * 구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날이 되면 구독 등록을 할 수 없습니다. 미입력 시 무기한입니다.
   * (yyyy-MM-dd)
   * @param sendInvoiceEmail
   * 인보이스 메일 발송 여부
   *
   * 미입력 시 고객 이메일이 있으면 발송합니다.
   * @param metadata
   * 사용자 정의 데이터
   * @param paymentOptions
   * 결제 옵션
   *
   * 매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
   * @param memo
   * 메모
   *
   * 고객사 내부 메모입니다.
   * @param invoiceEmailLocale
   * 인보이스 메일 언어
   *
   * 결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.
   *
   * @throws PreRegisterSubscriptionException
   */
  @JvmName("preRegisterSubscriptionSuspend")
  public suspend fun preRegisterSubscription(
    id: String? = null,
    customer: SubscriptionPreRegisterCustomerInput,
    items: List<SubscriptionItem>,
    discounts: List<SubscriptionDiscountApplication>? = null,
    endDate: String? = null,
    sendInvoiceEmail: Boolean? = null,
    metadata: Map_String? = null,
    paymentOptions: SubscriptionPaymentOptions? = null,
    memo: String? = null,
    invoiceEmailLocale: SubscriptionInvoiceEmailLocale? = null,
  ): PreRegisterSubscriptionResponse {
    val requestBody = PreRegisterSubscriptionBody(
      storeId = storeId,
      id = id,
      customer = customer,
      items = items,
      discounts = discounts,
      endDate = endDate,
      sendInvoiceEmail = sendInvoiceEmail,
      metadata = metadata,
      paymentOptions = paymentOptions,
      memo = memo,
      invoiceEmailLocale = invoiceEmailLocale,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("subscriptions", "pre-register")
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
        json.decodeFromString<PreRegisterSubscriptionError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionAlreadyExistsError -> throw SubscriptionAlreadyExistsException(httpBodyDecoded)
        is SubscriptionCurrencyMismatchError -> throw SubscriptionCurrencyMismatchException(httpBodyDecoded)
        is SubscriptionCustomerEmailRequiredError -> throw SubscriptionCustomerEmailRequiredException(httpBodyDecoded)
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
      json.decodeFromString<PreRegisterSubscriptionResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("preRegisterSubscription")
  public fun preRegisterSubscriptionFuture(
    id: String? = null,
    customer: SubscriptionPreRegisterCustomerInput,
    items: List<SubscriptionItem>,
    discounts: List<SubscriptionDiscountApplication>? = null,
    endDate: String? = null,
    sendInvoiceEmail: Boolean? = null,
    metadata: Map_String? = null,
    paymentOptions: SubscriptionPaymentOptions? = null,
    memo: String? = null,
    invoiceEmailLocale: SubscriptionInvoiceEmailLocale? = null,
  ): CompletableFuture<PreRegisterSubscriptionResponse> = GlobalScope.future { preRegisterSubscription(id, customer, items, discounts, endDate, sendInvoiceEmail, metadata, paymentOptions, memo, invoiceEmailLocale) }


  /**
   * 구독 조회
   *
   * 주어진 아이디로 구독을 조회합니다. 붙어 있는 할인과 다음 청구 예정 시각이 함께 내려갑니다.
   *
   * @param subscriptionId
   * 구독 아이디
   *
   * @throws GetSubscriptionException
   */
  @JvmName("getSubscriptionSuspend")
  public suspend fun getSubscription(
    subscriptionId: String,
  ): GetSubscriptionResponse {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString())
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
        json.decodeFromString<GetSubscriptionError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscription")
  public fun getSubscriptionFuture(
    subscriptionId: String,
  ): CompletableFuture<GetSubscriptionResponse> = GlobalScope.future { getSubscription(subscriptionId) }


  /**
   * 구독 수정
   *
   * 구독을 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 변경은 다음 결제부터 반영됩니다. 일할 계산은 하지 않습니다.
   *
   * @param subscriptionId
   * 구독 아이디
   * @param items
   * 구독 항목
   *
   * 전체 교체입니다. 추가·삭제·수량 변경을 한 번에 보냅니다. 정기 과금 상품이 하나 이상 있어야 하고, 담긴 정기 상품들의 청구 주기와 담긴 상품들의 통화가 같아야 합니다. 시작한 구독은 청구 주기나 통화가 다른 상품으로 바꿀 수 없고, 사전 등록 상태(구독 등록 전)에서는 새 상품의 청구 주기와 통화를 따릅니다. 통화가 바뀔 때 통화가 다른 정액 할인이 붙어 있으면 바꿀 수 없으니 할인을 먼저 떼어야 합니다. 일회성 상품은 첫 회차에만 청구되므로, 첫 회차를 청구한 뒤에는 일회성 상품을 새로 담을 수 없습니다.
   * @param endDate
   * 구독 종료일
   *
   * 구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. null을 보내면 무기한이 됩니다.
   * (yyyy-MM-dd)
   * @param sendInvoiceEmail
   * 인보이스 메일 발송 여부
   *
   * null을 보내도 무시됩니다.
   * @param nextBillingDate
   * 다음 청구일
   *
   * 정기결제일을 옮깁니다. 오늘보다 뒤이고 종료일보다 앞이어야 하며, 지정한 날짜가 새 청구 기준일이 됩니다. 기준 시각과 회차 번호는 유지됩니다. 사전 등록한 구독은 구독 등록 전에 지정할 수 없습니다. null을 보내도 무시됩니다.
   * (yyyy-MM-dd)
   * @param metadata
   * 사용자 정의 데이터
   *
   * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
   * @param paymentOptions
   * 결제 옵션
   *
   * 입력한 필드만 고치고, null을 보낸 필드는 지웁니다. 다음 결제와 실패한 인보이스의 재시도부터 반영됩니다. 고객에게 등록된 결제수단이 있으면 고친 값으로 결제할 수 있는지 미리 확인하고, 결제할 수 없으면 수정하지 않습니다. 결제 옵션 자체에 null을 보내면 무시됩니다.
   * @param memo
   * 메모
   *
   * 고객사 내부 메모입니다. null을 보내면 지웁니다.
   * @param invoiceEmailLocale
   * 인보이스 메일 언어
   *
   * 다음에 보내는 결제 결과 메일부터 반영됩니다. null을 보내면 지우고, 이후 메일은 한국어로 보냅니다.
   *
   * @throws UpdateSubscriptionException
   */
  @JvmName("updateSubscriptionSuspend")
  public suspend fun updateSubscription(
    subscriptionId: String,
    items: List<SubscriptionItem>? = null,
    endDate: String? = null,
    sendInvoiceEmail: Boolean? = null,
    nextBillingDate: String? = null,
    metadata: Map_String? = null,
    paymentOptions: UpdateSubscriptionBodyPaymentOptions? = null,
    memo: String? = null,
    invoiceEmailLocale: SubscriptionInvoiceEmailLocale? = null,
  ): UpdateSubscriptionResponse {
    val requestBody = UpdateSubscriptionBody(
      storeId = storeId,
      items = items,
      endDate = endDate,
      sendInvoiceEmail = sendInvoiceEmail,
      nextBillingDate = nextBillingDate,
      metadata = metadata,
      paymentOptions = paymentOptions,
      memo = memo,
      invoiceEmailLocale = invoiceEmailLocale,
    )
    val httpResponse = client.patch(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString())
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
        json.decodeFromString<UpdateSubscriptionError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionCurrencyMismatchError -> throw SubscriptionCurrencyMismatchException(httpBodyDecoded)
        is SubscriptionCustomerEmailRequiredError -> throw SubscriptionCustomerEmailRequiredException(httpBodyDecoded)
        is SubscriptionIntervalMismatchError -> throw SubscriptionIntervalMismatchException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is SubscriptionOneTimeProductNotAddableError -> throw SubscriptionOneTimeProductNotAddableException(httpBodyDecoded)
        is SubscriptionProductArchivedError -> throw SubscriptionProductArchivedException(httpBodyDecoded)
        is SubscriptionProductBillingPausedError -> throw SubscriptionProductBillingPausedException(httpBodyDecoded)
        is SubscriptionProductNotFoundError -> throw SubscriptionProductNotFoundException(httpBodyDecoded)
        is SubscriptionStatusNotAllowedError -> throw SubscriptionStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<UpdateSubscriptionResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("updateSubscription")
  public fun updateSubscriptionFuture(
    subscriptionId: String,
    items: List<SubscriptionItem>? = null,
    endDate: String? = null,
    sendInvoiceEmail: Boolean? = null,
    nextBillingDate: String? = null,
    metadata: Map_String? = null,
    paymentOptions: UpdateSubscriptionBodyPaymentOptions? = null,
    memo: String? = null,
    invoiceEmailLocale: SubscriptionInvoiceEmailLocale? = null,
  ): CompletableFuture<UpdateSubscriptionResponse> = GlobalScope.future { updateSubscription(subscriptionId, items, endDate, sendInvoiceEmail, nextBillingDate, metadata, paymentOptions, memo, invoiceEmailLocale) }


  /**
   * 구독 해지
   *
   * 구독을 해지합니다. 해지한 구독은 다시 살릴 수 없습니다.
   *
   * @param subscriptionId
   * 구독 아이디
   *
   * @throws CancelSubscriptionException
   */
  @JvmName("cancelSubscriptionSuspend")
  public suspend fun cancelSubscription(
    subscriptionId: String,
  ): CancelSubscriptionResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString(), "cancel")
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
        json.decodeFromString<CancelSubscriptionError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<CancelSubscriptionResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("cancelSubscription")
  public fun cancelSubscriptionFuture(
    subscriptionId: String,
  ): CompletableFuture<CancelSubscriptionResponse> = GlobalScope.future { cancelSubscription(subscriptionId) }


  /**
   * 테스트 구독 즉시 청구
   *
   * 테스트 고객의 구독을 지금 한 회차 청구합니다. 다음 청구 예정 회차를 앞당겨 청구하며, 결제 실패를 시험하려면 실패 시뮬레이션을 켭니다.
   *
   * @param subscriptionId
   * 구독 아이디
   * @param simulateFailure
   * 실패 시뮬레이션 여부
   *
   * true면 결제사에 요청하지 않고 결제 실패로 처리합니다. 실패 웹훅과 미완료 상태를 시험할 때 씁니다.
   *
   * @throws ChargeTestSubscriptionException
   */
  @JvmName("chargeTestSubscriptionSuspend")
  public suspend fun chargeTestSubscription(
    subscriptionId: String,
    simulateFailure: Boolean? = null,
  ): ChargeTestSubscriptionResponse {
    val requestBody = ChargeTestSubscriptionBody(
      storeId = storeId,
      simulateFailure = simulateFailure,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString(), "charge-test")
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
        json.decodeFromString<ChargeTestSubscriptionError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionCustomerHasNoBillingKeyError -> throw SubscriptionCustomerHasNoBillingKeyException(httpBodyDecoded)
        is SubscriptionCustomerNotInTestModeError -> throw SubscriptionCustomerNotInTestModeException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is SubscriptionProductBillingPausedError -> throw SubscriptionProductBillingPausedException(httpBodyDecoded)
        is SubscriptionStatusNotAllowedError -> throw SubscriptionStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ChargeTestSubscriptionResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("chargeTestSubscription")
  public fun chargeTestSubscriptionFuture(
    subscriptionId: String,
    simulateFailure: Boolean? = null,
  ): CompletableFuture<ChargeTestSubscriptionResponse> = GlobalScope.future { chargeTestSubscription(subscriptionId, simulateFailure) }


  /**
   * 구독에 붙은 할인 조회
   *
   * 구독에 붙어 있는 할인을 남은 회차와 상태와 함께 조회합니다. 제거된 할인은 빠집니다.
   *
   * @param subscriptionId
   * 구독 아이디
   *
   * @throws GetSubscriptionDiscountUsagesException
   */
  @JvmName("getSubscriptionDiscountUsagesSuspend")
  public suspend fun getSubscriptionDiscountUsages(
    subscriptionId: String,
  ): GetSubscriptionDiscountUsagesResponse {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString(), "discounts")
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
        json.decodeFromString<GetSubscriptionDiscountUsagesError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionDiscountUsagesResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionDiscountUsages")
  public fun getSubscriptionDiscountUsagesFuture(
    subscriptionId: String,
  ): CompletableFuture<GetSubscriptionDiscountUsagesResponse> = GlobalScope.future { getSubscriptionDiscountUsages(subscriptionId) }


  /**
   * 구독에 할인 추가
   *
   * 구독에 할인을 붙입니다. 다음 결제부터 적용되며 결제 직전까지 추가할 수 있습니다. 개수 제한은 없고 같은 할인을 중복해서 붙일 수는 없습니다.
   *
   * @param subscriptionId
   * 구독 아이디
   * @param discountId
   * 붙일 할인 아이디
   * @param appliesTo
   * 적용 범위
   *
   * 같은 할인을 상품 범위로 여러 번 붙일 수 있으나 상품이 겹치면 안 되고, 구독 전체 범위는 하나만 둘 수 있습니다.
   * @param duration
   * 지속 방식
   *
   * @throws AddSubscriptionDiscountException
   */
  @JvmName("addSubscriptionDiscountSuspend")
  public suspend fun addSubscriptionDiscount(
    subscriptionId: String,
    discountId: String,
    appliesTo: SubscriptionDiscountAppliesTo,
    duration: SubscriptionDiscountDuration,
  ): AddSubscriptionDiscountResponse {
    val requestBody = AddSubscriptionDiscountBody(
      storeId = storeId,
      discountId = discountId,
      appliesTo = appliesTo,
      duration = duration,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString(), "discounts")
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
        json.decodeFromString<AddSubscriptionDiscountError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionDiscountAlreadyAppliedError -> throw SubscriptionDiscountAlreadyAppliedException(httpBodyDecoded)
        is SubscriptionDiscountArchivedError -> throw SubscriptionDiscountArchivedException(httpBodyDecoded)
        is SubscriptionDiscountCurrencyMismatchError -> throw SubscriptionDiscountCurrencyMismatchException(httpBodyDecoded)
        is SubscriptionDiscountNotFoundError -> throw SubscriptionDiscountNotFoundException(httpBodyDecoded)
        is SubscriptionDiscountProductsNotInSubscriptionError -> throw SubscriptionDiscountProductsNotInSubscriptionException(httpBodyDecoded)
        is SubscriptionDiscountRedeemByPassedError -> throw SubscriptionDiscountRedeemByPassedException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is SubscriptionStatusNotAllowedError -> throw SubscriptionStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<AddSubscriptionDiscountResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("addSubscriptionDiscount")
  public fun addSubscriptionDiscountFuture(
    subscriptionId: String,
    discountId: String,
    appliesTo: SubscriptionDiscountAppliesTo,
    duration: SubscriptionDiscountDuration,
  ): CompletableFuture<AddSubscriptionDiscountResponse> = GlobalScope.future { addSubscriptionDiscount(subscriptionId, discountId, appliesTo, duration) }


  /**
   * 구독에서 할인 제거
   *
   * 구독에서 할인을 제거합니다. 적용 범위를 지정하면 그 범위로 붙은 것만, 지정하지 않으면 그 할인이 붙은 모든 범위를 제거합니다. 다음 결제부터 그 할인이 적용되지 않습니다. 붙어 있지 않으면 아무 일도 하지 않습니다.
   *
   * @param subscriptionId
   * 구독 아이디
   * @param discountId
   * 제거할 할인 아이디
   * @param appliesTo
   * 제거할 적용 범위
   *
   * 미입력 시 그 할인이 붙은 모든 범위를 제거합니다.
   *
   * @throws RemoveSubscriptionDiscountException
   */
  @JvmName("removeSubscriptionDiscountSuspend")
  public suspend fun removeSubscriptionDiscount(
    subscriptionId: String,
    discountId: String,
    appliesTo: SubscriptionDiscountAppliesTo? = null,
  ): RemoveSubscriptionDiscountResponse {
    val requestBody = RemoveSubscriptionDiscountBody(
      appliesTo = appliesTo,
    )
    val httpResponse = client.delete(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString(), "discounts", discountId.toString())
        if (storeId != null) this.parameters.append("storeId", storeId.toString())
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
        json.decodeFromString<RemoveSubscriptionDiscountError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is SubscriptionStatusNotAllowedError -> throw SubscriptionStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<RemoveSubscriptionDiscountResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("removeSubscriptionDiscount")
  public fun removeSubscriptionDiscountFuture(
    subscriptionId: String,
    discountId: String,
    appliesTo: SubscriptionDiscountAppliesTo? = null,
  ): CompletableFuture<RemoveSubscriptionDiscountResponse> = GlobalScope.future { removeSubscriptionDiscount(subscriptionId, discountId, appliesTo) }


  /**
   * 다음 인보이스 미리보기
   *
   * 구독의 다음 회차가 어떻게 청구될지 미리 계산해 보여줍니다. 실제 인보이스를 만들지는 않습니다.
   *
   * @param subscriptionId
   * 구독 아이디
   *
   * @throws PreviewSubscriptionInvoiceException
   */
  @JvmName("previewSubscriptionInvoiceSuspend")
  public suspend fun previewSubscriptionInvoice(
    subscriptionId: String,
  ): PreviewSubscriptionInvoiceResponse {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString(), "invoice-preview")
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
        json.decodeFromString<PreviewSubscriptionInvoiceError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is SubscriptionStatusNotAllowedError -> throw SubscriptionStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<PreviewSubscriptionInvoiceResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("previewSubscriptionInvoice")
  public fun previewSubscriptionInvoiceFuture(
    subscriptionId: String,
  ): CompletableFuture<PreviewSubscriptionInvoiceResponse> = GlobalScope.future { previewSubscriptionInvoice(subscriptionId) }


  /**
   * 구독의 인보이스 다건 조회
   *
   * 한 구독의 인보이스를 청구 일시 역순으로 조회합니다.
   *
   * @param subscriptionId
   * 구독 아이디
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
   * @throws GetSubscriptionInvoicesException
   */
  @JvmName("getSubscriptionInvoicesSuspend")
  public suspend fun getSubscriptionInvoices(
    subscriptionId: String,
    page: PageInput,
    from: Instant? = null,
    to: Instant? = null,
  ): GetSubscriptionInvoicesResponse {
    val requestBody = GetSubscriptionInvoicesBody(
      storeId = storeId,
      page = page,
      from = from,
      to = to,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString(), "invoices")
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
        json.decodeFromString<GetSubscriptionInvoicesError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionInvoicesResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionInvoices")
  public fun getSubscriptionInvoicesFuture(
    subscriptionId: String,
    page: PageInput,
    from: Instant? = null,
    to: Instant? = null,
  ): CompletableFuture<GetSubscriptionInvoicesResponse> = GlobalScope.future { getSubscriptionInvoices(subscriptionId, page, from, to) }


  /**
   * 구독 일시중지
   *
   * 구독을 일시중지합니다. 중지 중에는 인보이스 생성과 결제가 없습니다.
   *
   * @param subscriptionId
   * 구독 아이디
   *
   * @throws PauseSubscriptionException
   */
  @JvmName("pauseSubscriptionSuspend")
  public suspend fun pauseSubscription(
    subscriptionId: String,
  ): PauseSubscriptionResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString(), "pause")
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
        json.decodeFromString<PauseSubscriptionError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is SubscriptionStatusNotAllowedError -> throw SubscriptionStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<PauseSubscriptionResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("pauseSubscription")
  public fun pauseSubscriptionFuture(
    subscriptionId: String,
  ): CompletableFuture<PauseSubscriptionResponse> = GlobalScope.future { pauseSubscription(subscriptionId) }


  /**
   * 구독 재개
   *
   * 일시중지한 구독을 재개합니다. 청구 기준일과 기준 시각을 유지하므로 원래 정기결제일에 다음 인보이스를 만듭니다.
   *
   * @param subscriptionId
   * 구독 아이디
   *
   * @throws ResumeSubscriptionException
   */
  @JvmName("resumeSubscriptionSuspend")
  public suspend fun resumeSubscription(
    subscriptionId: String,
  ): ResumeSubscriptionResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("subscriptions", subscriptionId.toString(), "resume")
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
        json.decodeFromString<ResumeSubscriptionError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is SubscriptionStatusNotAllowedError -> throw SubscriptionStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ResumeSubscriptionResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("resumeSubscription")
  public fun resumeSubscriptionFuture(
    subscriptionId: String,
  ): CompletableFuture<ResumeSubscriptionResponse> = GlobalScope.future { resumeSubscription(subscriptionId) }

  public val customer: CustomerClient = CustomerClient(apiSecret, apiBase, storeId)
  public val discount: DiscountClient = DiscountClient(apiSecret, apiBase, storeId)
  public val invoiceEmailTemplate: InvoiceEmailTemplateClient = InvoiceEmailTemplateClient(apiSecret, apiBase, storeId)
  public val invoice: InvoiceClient = InvoiceClient(apiSecret, apiBase, storeId)
  public val product: ProductClient = ProductClient(apiSecret, apiBase, storeId)
  override fun close() {
    customer.close()
    discount.close()
    invoiceEmailTemplate.close()
    invoice.close()
    product.close()
    client.close()
  }
}

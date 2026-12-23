package io.portone.sdk.server.subscription.invoice

import io.ktor.client.HttpClient
import io.ktor.client.call.body
import io.ktor.client.engine.okhttp.OkHttp
import io.ktor.client.plugins.HttpTimeout
import io.ktor.client.request.`get`
import io.ktor.client.request.accept
import io.ktor.client.request.headers
import io.ktor.client.request.post
import io.ktor.client.request.setBody
import io.ktor.http.ContentType
import io.ktor.http.HttpHeaders
import io.ktor.http.appendPathSegments
import io.ktor.http.contentType
import io.ktor.http.userAgent
import io.portone.sdk.server.USER_AGENT
import io.portone.sdk.server.appendApiPathSegments
import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.common.SortOrder
import io.portone.sdk.server.common.SubscriptionInvoiceSettlementMethod
import io.portone.sdk.server.common.SubscriptionInvoiceStatus
import io.portone.sdk.server.errors.CancelSubscriptionInvoiceError
import io.portone.sdk.server.errors.CancelSubscriptionInvoiceException
import io.portone.sdk.server.errors.CreateSubscriptionInvoiceError
import io.portone.sdk.server.errors.CreateSubscriptionInvoiceException
import io.portone.sdk.server.errors.ForbiddenError
import io.portone.sdk.server.errors.ForbiddenException
import io.portone.sdk.server.errors.GetSubscriptionInvoiceError
import io.portone.sdk.server.errors.GetSubscriptionInvoiceException
import io.portone.sdk.server.errors.GetSubscriptionInvoiceStatsError
import io.portone.sdk.server.errors.GetSubscriptionInvoiceStatsException
import io.portone.sdk.server.errors.GetSubscriptionInvoicesAllError
import io.portone.sdk.server.errors.GetSubscriptionInvoicesAllException
import io.portone.sdk.server.errors.InvalidRequestError
import io.portone.sdk.server.errors.InvalidRequestException
import io.portone.sdk.server.errors.RegenerateSubscriptionInvoiceError
import io.portone.sdk.server.errors.RegenerateSubscriptionInvoiceException
import io.portone.sdk.server.errors.RetrySubscriptionInvoiceError
import io.portone.sdk.server.errors.RetrySubscriptionInvoiceException
import io.portone.sdk.server.errors.SettleSubscriptionInvoiceError
import io.portone.sdk.server.errors.SettleSubscriptionInvoiceException
import io.portone.sdk.server.errors.SubscriptionCustomerHasNoBillingKeyError
import io.portone.sdk.server.errors.SubscriptionCustomerHasNoBillingKeyException
import io.portone.sdk.server.errors.SubscriptionInvoiceAlreadyRegeneratedError
import io.portone.sdk.server.errors.SubscriptionInvoiceAlreadyRegeneratedException
import io.portone.sdk.server.errors.SubscriptionInvoiceNotFoundError
import io.portone.sdk.server.errors.SubscriptionInvoiceNotFoundException
import io.portone.sdk.server.errors.SubscriptionInvoiceStatusNotAllowedError
import io.portone.sdk.server.errors.SubscriptionInvoiceStatusNotAllowedException
import io.portone.sdk.server.errors.SubscriptionNotFoundError
import io.portone.sdk.server.errors.SubscriptionNotFoundException
import io.portone.sdk.server.errors.SubscriptionProductBillingPausedError
import io.portone.sdk.server.errors.SubscriptionProductBillingPausedException
import io.portone.sdk.server.errors.SubscriptionProductNotFoundError
import io.portone.sdk.server.errors.SubscriptionProductNotFoundException
import io.portone.sdk.server.errors.SubscriptionStatusNotAllowedError
import io.portone.sdk.server.errors.SubscriptionStatusNotAllowedException
import io.portone.sdk.server.errors.UnauthorizedError
import io.portone.sdk.server.errors.UnauthorizedException
import io.portone.sdk.server.errors.UnknownException
import io.portone.sdk.server.subscription.invoice.CancelSubscriptionInvoiceResponse
import io.portone.sdk.server.subscription.invoice.CreateSubscriptionInvoiceBody
import io.portone.sdk.server.subscription.invoice.CreateSubscriptionInvoiceResponse
import io.portone.sdk.server.subscription.invoice.GetSubscriptionInvoiceResponse
import io.portone.sdk.server.subscription.invoice.GetSubscriptionInvoiceStatsBody
import io.portone.sdk.server.subscription.invoice.GetSubscriptionInvoiceStatsResponse
import io.portone.sdk.server.subscription.invoice.GetSubscriptionInvoicesAllBody
import io.portone.sdk.server.subscription.invoice.GetSubscriptionInvoicesAllResponse
import io.portone.sdk.server.subscription.invoice.RegenerateSubscriptionInvoiceResponse
import io.portone.sdk.server.subscription.invoice.RetrySubscriptionInvoiceResponse
import io.portone.sdk.server.subscription.invoice.SettleSubscriptionInvoiceBody
import io.portone.sdk.server.subscription.invoice.SettleSubscriptionInvoiceResponse
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceFilterInput
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceItemForm
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceSortBy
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
public class InvoiceClient(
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
   * 구독 인보이스 다건 조회
   *
   * 상점의 구독 인보이스를 조건에 맞춰 조회합니다. 기본은 생성 일시 역순입니다.
   *
   * @param page
   * 페이지 정보
   * @param statuses
   * 인보이스 상태 리스트
   *
   * 미입력 시 모든 상태를 조회합니다.
   * @param filter
   * 조회 조건
   * @param sortBy
   * 정렬 기준
   *
   * 미입력 시 조회 기준 시점입니다.
   * @param sortOrder
   * 정렬 방향
   *
   * 미입력 시 내림차순입니다.
   *
   * @throws GetSubscriptionInvoicesAllException
   */
  @JvmName("getSubscriptionInvoicesAllSuspend")
  public suspend fun getSubscriptionInvoicesAll(
    page: PageInput,
    statuses: List<SubscriptionInvoiceStatus>? = null,
    filter: SubscriptionInvoiceFilterInput? = null,
    sortBy: SubscriptionInvoiceSortBy? = null,
    sortOrder: SortOrder? = null,
  ): GetSubscriptionInvoicesAllResponse {
    val requestBody = GetSubscriptionInvoicesAllBody(
      storeId = storeId,
      page = page,
      statuses = statuses,
      filter = filter,
      sortBy = sortBy,
      sortOrder = sortOrder,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("invoices")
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
        json.decodeFromString<GetSubscriptionInvoicesAllError.Recognized>(httpBody)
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
      json.decodeFromString<GetSubscriptionInvoicesAllResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionInvoicesAll")
  public fun getSubscriptionInvoicesAllFuture(
    page: PageInput,
    statuses: List<SubscriptionInvoiceStatus>? = null,
    filter: SubscriptionInvoiceFilterInput? = null,
    sortBy: SubscriptionInvoiceSortBy? = null,
    sortOrder: SortOrder? = null,
  ): CompletableFuture<GetSubscriptionInvoicesAllResponse> = GlobalScope.future { getSubscriptionInvoicesAll(page, statuses, filter, sortBy, sortOrder) }


  /**
   * 구독 인보이스 수동 청구
   *
   * 정기 청구와 별개로 인보이스를 만들어 즉시 결제합니다. 결제 결과는 반환된 인보이스의 상태로 확인합니다.
   *
   * @param subscriptionId
   * 구독 아이디
   * @param items
   * 청구 항목
   *
   * 등록된 상품이나 임의 항목을 담을 수 있습니다.
   * @param memo
   * 메모
   *
   * @throws CreateSubscriptionInvoiceException
   */
  @JvmName("createSubscriptionInvoiceSuspend")
  public suspend fun createSubscriptionInvoice(
    subscriptionId: String,
    items: List<SubscriptionInvoiceItemForm>,
    memo: String? = null,
  ): CreateSubscriptionInvoiceResponse {
    val requestBody = CreateSubscriptionInvoiceBody(
      storeId = storeId,
      subscriptionId = subscriptionId,
      items = items,
      memo = memo,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("invoices")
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
        json.decodeFromString<CreateSubscriptionInvoiceError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionCustomerHasNoBillingKeyError -> throw SubscriptionCustomerHasNoBillingKeyException(httpBodyDecoded)
        is SubscriptionNotFoundError -> throw SubscriptionNotFoundException(httpBodyDecoded)
        is SubscriptionProductBillingPausedError -> throw SubscriptionProductBillingPausedException(httpBodyDecoded)
        is SubscriptionProductNotFoundError -> throw SubscriptionProductNotFoundException(httpBodyDecoded)
        is SubscriptionStatusNotAllowedError -> throw SubscriptionStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<CreateSubscriptionInvoiceResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("createSubscriptionInvoice")
  public fun createSubscriptionInvoiceFuture(
    subscriptionId: String,
    items: List<SubscriptionInvoiceItemForm>,
    memo: String? = null,
  ): CompletableFuture<CreateSubscriptionInvoiceResponse> = GlobalScope.future { createSubscriptionInvoice(subscriptionId, items, memo) }


  /**
   * 구독 인보이스 집계 조회
   *
   * 목록과 같은 조건으로 인보이스의 상태별 건수와 통화별 금액을 집계합니다. 상태별로 세므로 상태 조건은 받지 않습니다.
   *
   * @param filter
   * 조회 조건
   *
   * @throws GetSubscriptionInvoiceStatsException
   */
  @JvmName("getSubscriptionInvoiceStatsSuspend")
  public suspend fun getSubscriptionInvoiceStats(
    filter: SubscriptionInvoiceFilterInput? = null,
  ): GetSubscriptionInvoiceStatsResponse {
    val requestBody = GetSubscriptionInvoiceStatsBody(
      storeId = storeId,
      filter = filter,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("invoices-stats")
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
        json.decodeFromString<GetSubscriptionInvoiceStatsError.Recognized>(httpBody)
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
      json.decodeFromString<GetSubscriptionInvoiceStatsResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionInvoiceStats")
  public fun getSubscriptionInvoiceStatsFuture(
    filter: SubscriptionInvoiceFilterInput? = null,
  ): CompletableFuture<GetSubscriptionInvoiceStatsResponse> = GlobalScope.future { getSubscriptionInvoiceStats(filter) }


  /**
   * 구독 인보이스 취소
   *
   * 청구를 취소합니다. 결제 실패 상태의 인보이스만 취소할 수 있습니다. 결제 대기·결제 완료·수동 완납·취소 상태에서는 취소할 수 없습니다.
   *
   * @param invoiceId
   * 인보이스 아이디
   *
   * @throws CancelSubscriptionInvoiceException
   */
  @JvmName("cancelSubscriptionInvoiceSuspend")
  public suspend fun cancelSubscriptionInvoice(
    invoiceId: String,
  ): CancelSubscriptionInvoiceResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("invoices", invoiceId.toString(), "cancel")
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
        json.decodeFromString<CancelSubscriptionInvoiceError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionInvoiceNotFoundError -> throw SubscriptionInvoiceNotFoundException(httpBodyDecoded)
        is SubscriptionInvoiceStatusNotAllowedError -> throw SubscriptionInvoiceStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<CancelSubscriptionInvoiceResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("cancelSubscriptionInvoice")
  public fun cancelSubscriptionInvoiceFuture(
    invoiceId: String,
  ): CompletableFuture<CancelSubscriptionInvoiceResponse> = GlobalScope.future { cancelSubscriptionInvoice(invoiceId) }


  /**
   * 구독 인보이스 재생성
   *
   * 취소한 정기 청구 회차를 지금 시점의 상품·할인으로 다시 계산해 새 인보이스로 만들고 결제합니다. 원래 인보이스는 취소된 채로 남습니다. 금액을 그대로 다시 결제하려면 결제 재시도를 사용합니다.
   *
   * @param invoiceId
   * 인보이스 아이디
   *
   * @throws RegenerateSubscriptionInvoiceException
   */
  @JvmName("regenerateSubscriptionInvoiceSuspend")
  public suspend fun regenerateSubscriptionInvoice(
    invoiceId: String,
  ): RegenerateSubscriptionInvoiceResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("invoices", invoiceId.toString(), "regenerate")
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
        json.decodeFromString<RegenerateSubscriptionInvoiceError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionCustomerHasNoBillingKeyError -> throw SubscriptionCustomerHasNoBillingKeyException(httpBodyDecoded)
        is SubscriptionInvoiceAlreadyRegeneratedError -> throw SubscriptionInvoiceAlreadyRegeneratedException(httpBodyDecoded)
        is SubscriptionInvoiceNotFoundError -> throw SubscriptionInvoiceNotFoundException(httpBodyDecoded)
        is SubscriptionInvoiceStatusNotAllowedError -> throw SubscriptionInvoiceStatusNotAllowedException(httpBodyDecoded)
        is SubscriptionStatusNotAllowedError -> throw SubscriptionStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<RegenerateSubscriptionInvoiceResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("regenerateSubscriptionInvoice")
  public fun regenerateSubscriptionInvoiceFuture(
    invoiceId: String,
  ): CompletableFuture<RegenerateSubscriptionInvoiceResponse> = GlobalScope.future { regenerateSubscriptionInvoice(invoiceId) }


  /**
   * 구독 인보이스 결제 재시도
   *
   * 결제에 실패한 인보이스를 같은 금액으로 다시 결제합니다.
   *
   * @param invoiceId
   * 인보이스 아이디
   *
   * @throws RetrySubscriptionInvoiceException
   */
  @JvmName("retrySubscriptionInvoiceSuspend")
  public suspend fun retrySubscriptionInvoice(
    invoiceId: String,
  ): RetrySubscriptionInvoiceResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("invoices", invoiceId.toString(), "retry")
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
        json.decodeFromString<RetrySubscriptionInvoiceError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionCustomerHasNoBillingKeyError -> throw SubscriptionCustomerHasNoBillingKeyException(httpBodyDecoded)
        is SubscriptionInvoiceNotFoundError -> throw SubscriptionInvoiceNotFoundException(httpBodyDecoded)
        is SubscriptionInvoiceStatusNotAllowedError -> throw SubscriptionInvoiceStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<RetrySubscriptionInvoiceResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("retrySubscriptionInvoice")
  public fun retrySubscriptionInvoiceFuture(
    invoiceId: String,
  ): CompletableFuture<RetrySubscriptionInvoiceResponse> = GlobalScope.future { retrySubscriptionInvoice(invoiceId) }


  /**
   * 구독 인보이스 수동 완납
   *
   * 계좌 입금 등으로 대금을 따로 받은 인보이스를 완납 처리합니다.
   *
   * @param invoiceId
   * 인보이스 아이디
   * @param method
   * 완납 방법
   * @param paidAt
   * 입금 시각
   *
   * 실제로 돈을 받은 시각입니다. 지금보다 뒤일 수 없습니다.
   * @param depositorName
   * 입금자명
   *
   * 1자 이상 256자 이하입니다.
   * @param memo
   * 메모
   *
   * 완납 처리한 경위를 남겨둘 수 있습니다.
   *
   * @throws SettleSubscriptionInvoiceException
   */
  @JvmName("settleSubscriptionInvoiceSuspend")
  public suspend fun settleSubscriptionInvoice(
    invoiceId: String,
    method: SubscriptionInvoiceSettlementMethod,
    paidAt: Instant,
    depositorName: String? = null,
    memo: String? = null,
  ): SettleSubscriptionInvoiceResponse {
    val requestBody = SettleSubscriptionInvoiceBody(
      storeId = storeId,
      method = method,
      paidAt = paidAt,
      depositorName = depositorName,
      memo = memo,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("invoices", invoiceId.toString(), "settle")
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
        json.decodeFromString<SettleSubscriptionInvoiceError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionInvoiceNotFoundError -> throw SubscriptionInvoiceNotFoundException(httpBodyDecoded)
        is SubscriptionInvoiceStatusNotAllowedError -> throw SubscriptionInvoiceStatusNotAllowedException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<SettleSubscriptionInvoiceResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("settleSubscriptionInvoice")
  public fun settleSubscriptionInvoiceFuture(
    invoiceId: String,
    method: SubscriptionInvoiceSettlementMethod,
    paidAt: Instant,
    depositorName: String? = null,
    memo: String? = null,
  ): CompletableFuture<SettleSubscriptionInvoiceResponse> = GlobalScope.future { settleSubscriptionInvoice(invoiceId, method, paidAt, depositorName, memo) }


  /**
   * 구독 인보이스 조회
   *
   * 주어진 아이디로 구독 인보이스를 조회합니다.
   *
   * @param invoiceId
   * 인보이스 아이디
   *
   * @throws GetSubscriptionInvoiceException
   */
  @JvmName("getSubscriptionInvoiceSuspend")
  public suspend fun getSubscriptionInvoice(
    invoiceId: String,
  ): GetSubscriptionInvoiceResponse {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("invoices", invoiceId.toString())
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
        json.decodeFromString<GetSubscriptionInvoiceError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionInvoiceNotFoundError -> throw SubscriptionInvoiceNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionInvoiceResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionInvoice")
  public fun getSubscriptionInvoiceFuture(
    invoiceId: String,
  ): CompletableFuture<GetSubscriptionInvoiceResponse> = GlobalScope.future { getSubscriptionInvoice(invoiceId) }

  override fun close() {
    client.close()
  }
}

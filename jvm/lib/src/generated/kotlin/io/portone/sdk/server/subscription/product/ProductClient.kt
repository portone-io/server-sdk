package io.portone.sdk.server.subscription.product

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
import io.portone.sdk.server.common.Currency
import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.common.SortOrder
import io.portone.sdk.server.common.SubscriptionInterval
import io.portone.sdk.server.common.SubscriptionProductTaxType
import io.portone.sdk.server.errors.ArchiveSubscriptionProductError
import io.portone.sdk.server.errors.ArchiveSubscriptionProductException
import io.portone.sdk.server.errors.CreateSubscriptionProductError
import io.portone.sdk.server.errors.CreateSubscriptionProductException
import io.portone.sdk.server.errors.ForbiddenError
import io.portone.sdk.server.errors.ForbiddenException
import io.portone.sdk.server.errors.GetSubscriptionProductError
import io.portone.sdk.server.errors.GetSubscriptionProductException
import io.portone.sdk.server.errors.GetSubscriptionProductsError
import io.portone.sdk.server.errors.GetSubscriptionProductsException
import io.portone.sdk.server.errors.InvalidRequestError
import io.portone.sdk.server.errors.InvalidRequestException
import io.portone.sdk.server.errors.PauseSubscriptionProductBillingError
import io.portone.sdk.server.errors.PauseSubscriptionProductBillingException
import io.portone.sdk.server.errors.ResumeSubscriptionProductBillingError
import io.portone.sdk.server.errors.ResumeSubscriptionProductBillingException
import io.portone.sdk.server.errors.SubscriptionProductAlreadyExistsError
import io.portone.sdk.server.errors.SubscriptionProductAlreadyExistsException
import io.portone.sdk.server.errors.SubscriptionProductArchivedError
import io.portone.sdk.server.errors.SubscriptionProductArchivedException
import io.portone.sdk.server.errors.SubscriptionProductNotFoundError
import io.portone.sdk.server.errors.SubscriptionProductNotFoundException
import io.portone.sdk.server.errors.UnarchiveSubscriptionProductError
import io.portone.sdk.server.errors.UnarchiveSubscriptionProductException
import io.portone.sdk.server.errors.UnauthorizedError
import io.portone.sdk.server.errors.UnauthorizedException
import io.portone.sdk.server.errors.UnknownException
import io.portone.sdk.server.errors.UpdateSubscriptionProductError
import io.portone.sdk.server.errors.UpdateSubscriptionProductException
import io.portone.sdk.server.subscription.product.ArchiveSubscriptionProductResponse
import io.portone.sdk.server.subscription.product.CreateSubscriptionProductBody
import io.portone.sdk.server.subscription.product.CreateSubscriptionProductResponse
import io.portone.sdk.server.subscription.product.GetSubscriptionProductResponse
import io.portone.sdk.server.subscription.product.GetSubscriptionProductsBody
import io.portone.sdk.server.subscription.product.GetSubscriptionProductsResponse
import io.portone.sdk.server.subscription.product.PauseSubscriptionProductBillingResponse
import io.portone.sdk.server.subscription.product.ResumeSubscriptionProductBillingResponse
import io.portone.sdk.server.subscription.product.SubscriptionProductPricingType
import io.portone.sdk.server.subscription.product.SubscriptionProductSortBy
import io.portone.sdk.server.subscription.product.UnarchiveSubscriptionProductResponse
import io.portone.sdk.server.subscription.product.UpdateSubscriptionProductBody
import io.portone.sdk.server.subscription.product.UpdateSubscriptionProductResponse
import java.io.Closeable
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
public class ProductClient(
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
   * 구독 상품 다건 조회
   *
   * 조건에 맞는 구독 상품 리스트를 조회합니다.
   *
   * @param page
   * 페이지 정보
   * @param archived
   * 보관한 상품 포함 여부
   *
   * 미입력이거나 true면 보관한 상품도 포함해 조회하고, false면 보관하지 않은 상품만 조회합니다.
   * @param archivedOnly
   * 보관한 상품만 조회 여부
   *
   * true면 보관한 상품만 조회하며, 보관한 상품 포함 여부 입력은 무시합니다.
   * @param pricingTypes
   * 과금 유형 리스트
   *
   * 미입력 시 모든 과금 유형을 조회합니다.
   * @param taxTypes
   * 과세 구분 리스트
   *
   * 미입력 시 모든 과세 구분을 조회합니다.
   * @param billingPaused
   * 청구 중지 여부
   *
   * true면 청구가 중지된 상품만, false면 청구 중인 상품만 조회합니다. 미입력 시 모두 조회합니다.
   * @param metadata
   * 사용자 정의 데이터
   *
   * 입력한 key-value가 모두 일치하는 상품만 조회합니다.
   * @param sortBy
   * 정렬 기준
   *
   * 미입력 시 생성 일시입니다. 값이 같은 상품은 생성 일시 내림차순으로 정렬합니다.
   * @param sortOrder
   * 정렬 방향
   *
   * 미입력 시 내림차순입니다.
   *
   * @throws GetSubscriptionProductsException
   */
  @JvmName("getSubscriptionProductsSuspend")
  public suspend fun getSubscriptionProducts(
    page: PageInput,
    archived: Boolean? = null,
    archivedOnly: Boolean? = null,
    pricingTypes: List<SubscriptionProductPricingType>? = null,
    taxTypes: List<SubscriptionProductTaxType>? = null,
    billingPaused: Boolean? = null,
    metadata: Map_String? = null,
    sortBy: SubscriptionProductSortBy? = null,
    sortOrder: SortOrder? = null,
  ): GetSubscriptionProductsResponse {
    val requestBody = GetSubscriptionProductsBody(
      storeId = storeId,
      page = page,
      archived = archived,
      archivedOnly = archivedOnly,
      pricingTypes = pricingTypes,
      taxTypes = taxTypes,
      billingPaused = billingPaused,
      metadata = metadata,
      sortBy = sortBy,
      sortOrder = sortOrder,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("products")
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
        json.decodeFromString<GetSubscriptionProductsError.Recognized>(httpBody)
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
      json.decodeFromString<GetSubscriptionProductsResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionProducts")
  public fun getSubscriptionProductsFuture(
    page: PageInput,
    archived: Boolean? = null,
    archivedOnly: Boolean? = null,
    pricingTypes: List<SubscriptionProductPricingType>? = null,
    taxTypes: List<SubscriptionProductTaxType>? = null,
    billingPaused: Boolean? = null,
    metadata: Map_String? = null,
    sortBy: SubscriptionProductSortBy? = null,
    sortOrder: SortOrder? = null,
  ): CompletableFuture<GetSubscriptionProductsResponse> = GlobalScope.future { getSubscriptionProducts(page, archived, archivedOnly, pricingTypes, taxTypes, billingPaused, metadata, sortBy, sortOrder) }


  /**
   * 구독 상품 생성
   *
   * 구독 결제에 사용할 상품을 생성합니다.
   *
   * @param id
   * 상품 아이디
   *
   * 미입력 시 자동 생성됩니다.
   * @param name
   * 상품명
   * @param description
   * 상품 설명
   * @param pricingType
   * 과금 유형
   * @param interval
   * 청구 주기
   *
   * 정기 과금 상품에만 입력합니다.
   * @param amount
   * 상품 가격
   * @param currency
   * 통화
   *
   * KRW, USD, JPY만 지원합니다.
   * @param taxType
   * 과세 구분
   *
   * 미입력 시 과세입니다.
   * @param metadata
   * 사용자 정의 데이터
   *
   * @throws CreateSubscriptionProductException
   */
  @JvmName("createSubscriptionProductSuspend")
  public suspend fun createSubscriptionProduct(
    id: String? = null,
    name: String,
    description: String? = null,
    pricingType: SubscriptionProductPricingType,
    interval: SubscriptionInterval? = null,
    amount: Long,
    currency: Currency,
    taxType: SubscriptionProductTaxType? = null,
    metadata: Map_String? = null,
  ): CreateSubscriptionProductResponse {
    val requestBody = CreateSubscriptionProductBody(
      storeId = storeId,
      id = id,
      name = name,
      description = description,
      pricingType = pricingType,
      interval = interval,
      amount = amount,
      currency = currency,
      taxType = taxType,
      metadata = metadata,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("products")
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
        json.decodeFromString<CreateSubscriptionProductError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionProductAlreadyExistsError -> throw SubscriptionProductAlreadyExistsException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<CreateSubscriptionProductResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("createSubscriptionProduct")
  public fun createSubscriptionProductFuture(
    id: String? = null,
    name: String,
    description: String? = null,
    pricingType: SubscriptionProductPricingType,
    interval: SubscriptionInterval? = null,
    amount: Long,
    currency: Currency,
    taxType: SubscriptionProductTaxType? = null,
    metadata: Map_String? = null,
  ): CompletableFuture<CreateSubscriptionProductResponse> = GlobalScope.future { createSubscriptionProduct(id, name, description, pricingType, interval, amount, currency, taxType, metadata) }


  /**
   * 구독 상품 조회
   *
   * 주어진 아이디로 구독 상품을 조회합니다.
   *
   * @param productId
   * 구독 상품 아이디
   *
   * @throws GetSubscriptionProductException
   */
  @JvmName("getSubscriptionProductSuspend")
  public suspend fun getSubscriptionProduct(
    productId: String,
  ): GetSubscriptionProductResponse {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("products", productId.toString())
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
        json.decodeFromString<GetSubscriptionProductError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionProductNotFoundError -> throw SubscriptionProductNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionProductResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionProduct")
  public fun getSubscriptionProductFuture(
    productId: String,
  ): CompletableFuture<GetSubscriptionProductResponse> = GlobalScope.future { getSubscriptionProduct(productId) }


  /**
   * 구독 상품 수정
   *
   * 구독 상품을 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 보관된 상품은 수정할 수 없습니다.
   *
   * @param productId
   * 구독 상품 아이디
   * @param name
   * 상품명
   * @param description
   * 상품 설명
   *
   * null을 보내면 지웁니다.
   * @param amount
   * 상품 가격
   * @param taxType
   * 과세 구분
   *
   * 변경하면 이후에 생성되는 인보이스부터 반영됩니다.
   * @param metadata
   * 사용자 정의 데이터
   *
   * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
   *
   * @throws UpdateSubscriptionProductException
   */
  @JvmName("updateSubscriptionProductSuspend")
  public suspend fun updateSubscriptionProduct(
    productId: String,
    name: String? = null,
    description: String? = null,
    amount: Long? = null,
    taxType: SubscriptionProductTaxType? = null,
    metadata: Map_String? = null,
  ): UpdateSubscriptionProductResponse {
    val requestBody = UpdateSubscriptionProductBody(
      storeId = storeId,
      name = name,
      description = description,
      amount = amount,
      taxType = taxType,
      metadata = metadata,
    )
    val httpResponse = client.patch(apiBase) {
      url {
        this.appendApiPathSegments("products", productId.toString())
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
        json.decodeFromString<UpdateSubscriptionProductError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionProductArchivedError -> throw SubscriptionProductArchivedException(httpBodyDecoded)
        is SubscriptionProductNotFoundError -> throw SubscriptionProductNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<UpdateSubscriptionProductResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("updateSubscriptionProduct")
  public fun updateSubscriptionProductFuture(
    productId: String,
    name: String? = null,
    description: String? = null,
    amount: Long? = null,
    taxType: SubscriptionProductTaxType? = null,
    metadata: Map_String? = null,
  ): CompletableFuture<UpdateSubscriptionProductResponse> = GlobalScope.future { updateSubscriptionProduct(productId, name, description, amount, taxType, metadata) }


  /**
   * 구독 상품 보관
   *
   * 구독 상품을 보관합니다. 보관된 상품은 새 구독에 담을 수 없고, 기존 구독의 청구는 유지됩니다.
   *
   * @param productId
   * 구독 상품 아이디
   *
   * @throws ArchiveSubscriptionProductException
   */
  @JvmName("archiveSubscriptionProductSuspend")
  public suspend fun archiveSubscriptionProduct(
    productId: String,
  ): ArchiveSubscriptionProductResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("products", productId.toString(), "archive")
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
        json.decodeFromString<ArchiveSubscriptionProductError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionProductNotFoundError -> throw SubscriptionProductNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ArchiveSubscriptionProductResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("archiveSubscriptionProduct")
  public fun archiveSubscriptionProductFuture(
    productId: String,
  ): CompletableFuture<ArchiveSubscriptionProductResponse> = GlobalScope.future { archiveSubscriptionProduct(productId) }


  /**
   * 구독 상품 청구 중지
   *
   * 구독 상품의 청구를 중지합니다. 이 상품이 담긴 구독은 해당 회차를 청구하지 않습니다.
   *
   * @param productId
   * 구독 상품 아이디
   *
   * @throws PauseSubscriptionProductBillingException
   */
  @JvmName("pauseSubscriptionProductBillingSuspend")
  public suspend fun pauseSubscriptionProductBilling(
    productId: String,
  ): PauseSubscriptionProductBillingResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("products", productId.toString(), "pause-billing")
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
        json.decodeFromString<PauseSubscriptionProductBillingError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionProductNotFoundError -> throw SubscriptionProductNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<PauseSubscriptionProductBillingResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("pauseSubscriptionProductBilling")
  public fun pauseSubscriptionProductBillingFuture(
    productId: String,
  ): CompletableFuture<PauseSubscriptionProductBillingResponse> = GlobalScope.future { pauseSubscriptionProductBilling(productId) }


  /**
   * 구독 상품 청구 재개
   *
   * 중지된 구독 상품의 청구를 다시 시작합니다.
   *
   * @param productId
   * 구독 상품 아이디
   *
   * @throws ResumeSubscriptionProductBillingException
   */
  @JvmName("resumeSubscriptionProductBillingSuspend")
  public suspend fun resumeSubscriptionProductBilling(
    productId: String,
  ): ResumeSubscriptionProductBillingResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("products", productId.toString(), "resume-billing")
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
        json.decodeFromString<ResumeSubscriptionProductBillingError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionProductNotFoundError -> throw SubscriptionProductNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ResumeSubscriptionProductBillingResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("resumeSubscriptionProductBilling")
  public fun resumeSubscriptionProductBillingFuture(
    productId: String,
  ): CompletableFuture<ResumeSubscriptionProductBillingResponse> = GlobalScope.future { resumeSubscriptionProductBilling(productId) }


  /**
   * 구독 상품 보관 해제
   *
   * 보관된 구독 상품의 보관을 해제해 다시 새 구독에 담을 수 있게 합니다.
   *
   * @param productId
   * 구독 상품 아이디
   *
   * @throws UnarchiveSubscriptionProductException
   */
  @JvmName("unarchiveSubscriptionProductSuspend")
  public suspend fun unarchiveSubscriptionProduct(
    productId: String,
  ): UnarchiveSubscriptionProductResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("products", productId.toString(), "unarchive")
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
        json.decodeFromString<UnarchiveSubscriptionProductError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionProductNotFoundError -> throw SubscriptionProductNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<UnarchiveSubscriptionProductResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("unarchiveSubscriptionProduct")
  public fun unarchiveSubscriptionProductFuture(
    productId: String,
  ): CompletableFuture<UnarchiveSubscriptionProductResponse> = GlobalScope.future { unarchiveSubscriptionProduct(productId) }

  override fun close() {
    client.close()
  }
}

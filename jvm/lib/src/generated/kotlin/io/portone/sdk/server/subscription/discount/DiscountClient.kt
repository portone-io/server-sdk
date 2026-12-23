package io.portone.sdk.server.subscription.discount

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
import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.common.SubscriptionDiscountType
import io.portone.sdk.server.errors.ArchiveSubscriptionDiscountError
import io.portone.sdk.server.errors.ArchiveSubscriptionDiscountException
import io.portone.sdk.server.errors.CreateSubscriptionDiscountError
import io.portone.sdk.server.errors.CreateSubscriptionDiscountException
import io.portone.sdk.server.errors.ForbiddenError
import io.portone.sdk.server.errors.ForbiddenException
import io.portone.sdk.server.errors.GetSubscriptionDiscountError
import io.portone.sdk.server.errors.GetSubscriptionDiscountException
import io.portone.sdk.server.errors.GetSubscriptionDiscountsError
import io.portone.sdk.server.errors.GetSubscriptionDiscountsException
import io.portone.sdk.server.errors.InvalidRequestError
import io.portone.sdk.server.errors.InvalidRequestException
import io.portone.sdk.server.errors.SubscriptionDiscountAlreadyExistsError
import io.portone.sdk.server.errors.SubscriptionDiscountAlreadyExistsException
import io.portone.sdk.server.errors.SubscriptionDiscountNotFoundError
import io.portone.sdk.server.errors.SubscriptionDiscountNotFoundException
import io.portone.sdk.server.errors.UnarchiveSubscriptionDiscountError
import io.portone.sdk.server.errors.UnarchiveSubscriptionDiscountException
import io.portone.sdk.server.errors.UnauthorizedError
import io.portone.sdk.server.errors.UnauthorizedException
import io.portone.sdk.server.errors.UnknownException
import io.portone.sdk.server.errors.UpdateSubscriptionDiscountError
import io.portone.sdk.server.errors.UpdateSubscriptionDiscountException
import io.portone.sdk.server.subscription.discount.ArchiveSubscriptionDiscountResponse
import io.portone.sdk.server.subscription.discount.CreateSubscriptionDiscountBody
import io.portone.sdk.server.subscription.discount.CreateSubscriptionDiscountResponse
import io.portone.sdk.server.subscription.discount.GetSubscriptionDiscountResponse
import io.portone.sdk.server.subscription.discount.GetSubscriptionDiscountsBody
import io.portone.sdk.server.subscription.discount.GetSubscriptionDiscountsResponse
import io.portone.sdk.server.subscription.discount.UnarchiveSubscriptionDiscountResponse
import io.portone.sdk.server.subscription.discount.UpdateSubscriptionDiscountBody
import io.portone.sdk.server.subscription.discount.UpdateSubscriptionDiscountResponse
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
public class DiscountClient(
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
   * 구독 할인 다건 조회
   *
   * 조건에 맞는 구독 할인 리스트를 조회합니다.
   *
   * @param page
   * 페이지 정보
   * @param archived
   * 보관한 할인 포함 여부
   *
   * 미입력이거나 true면 보관한 할인도 포함해 조회하고, false면 보관하지 않은 할인만 조회합니다.
   *
   * @throws GetSubscriptionDiscountsException
   */
  @JvmName("getSubscriptionDiscountsSuspend")
  public suspend fun getSubscriptionDiscounts(
    page: PageInput,
    archived: Boolean? = null,
  ): GetSubscriptionDiscountsResponse {
    val requestBody = GetSubscriptionDiscountsBody(
      storeId = storeId,
      page = page,
      archived = archived,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("discounts")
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
        json.decodeFromString<GetSubscriptionDiscountsError.Recognized>(httpBody)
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
      json.decodeFromString<GetSubscriptionDiscountsResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionDiscounts")
  public fun getSubscriptionDiscountsFuture(
    page: PageInput,
    archived: Boolean? = null,
  ): CompletableFuture<GetSubscriptionDiscountsResponse> = GlobalScope.future { getSubscriptionDiscounts(page, archived) }


  /**
   * 구독 할인 생성
   *
   * 구독에 붙여 인보이스 금액을 깎는 할인을 생성합니다.
   *
   * @param id
   * 할인 아이디
   *
   * 미입력 시 자동 생성됩니다.
   * @param name
   * 할인명
   * @param type
   * 할인 유형
   * @param value
   * 할인 값
   *
   * 정률은 1~100, 정액은 금액입니다.
   * @param currency
   * 통화
   *
   * 정액 할인에만 입력합니다. KRW, USD, JPY만 지원합니다.
   * @param redeemBy
   * 적용 마감일
   *
   * 날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
   * (yyyy-MM-dd)
   *
   * @throws CreateSubscriptionDiscountException
   */
  @JvmName("createSubscriptionDiscountSuspend")
  public suspend fun createSubscriptionDiscount(
    id: String? = null,
    name: String,
    type: SubscriptionDiscountType,
    value: Long,
    currency: Currency? = null,
    redeemBy: String? = null,
  ): CreateSubscriptionDiscountResponse {
    val requestBody = CreateSubscriptionDiscountBody(
      storeId = storeId,
      id = id,
      name = name,
      type = type,
      value = value,
      currency = currency,
      redeemBy = redeemBy,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("discounts")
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
        json.decodeFromString<CreateSubscriptionDiscountError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionDiscountAlreadyExistsError -> throw SubscriptionDiscountAlreadyExistsException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<CreateSubscriptionDiscountResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("createSubscriptionDiscount")
  public fun createSubscriptionDiscountFuture(
    id: String? = null,
    name: String,
    type: SubscriptionDiscountType,
    value: Long,
    currency: Currency? = null,
    redeemBy: String? = null,
  ): CompletableFuture<CreateSubscriptionDiscountResponse> = GlobalScope.future { createSubscriptionDiscount(id, name, type, value, currency, redeemBy) }


  /**
   * 구독 할인 조회
   *
   * 주어진 아이디로 구독 할인을 조회합니다. 보관된 할인도 조회됩니다.
   *
   * @param discountId
   * 구독 할인 아이디
   *
   * @throws GetSubscriptionDiscountException
   */
  @JvmName("getSubscriptionDiscountSuspend")
  public suspend fun getSubscriptionDiscount(
    discountId: String,
  ): GetSubscriptionDiscountResponse {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("discounts", discountId.toString())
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
        json.decodeFromString<GetSubscriptionDiscountError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionDiscountNotFoundError -> throw SubscriptionDiscountNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionDiscountResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionDiscount")
  public fun getSubscriptionDiscountFuture(
    discountId: String,
  ): CompletableFuture<GetSubscriptionDiscountResponse> = GlobalScope.future { getSubscriptionDiscount(discountId) }


  /**
   * 구독 할인 수정
   *
   * 구독 할인의 이름을 수정합니다. 적용 마감일이 지난 할인도 이름은 바꿀 수 있습니다. 할인 조건과 적용 마감일은 생성 후 바꿀 수 없으므로 바꾸려면 새 할인을 만들어야 합니다.
   *
   * @param discountId
   * 구독 할인 아이디
   * @param name
   * 할인명
   *
   * @throws UpdateSubscriptionDiscountException
   */
  @JvmName("updateSubscriptionDiscountSuspend")
  public suspend fun updateSubscriptionDiscount(
    discountId: String,
    name: String? = null,
  ): UpdateSubscriptionDiscountResponse {
    val requestBody = UpdateSubscriptionDiscountBody(
      storeId = storeId,
      name = name,
    )
    val httpResponse = client.patch(apiBase) {
      url {
        this.appendApiPathSegments("discounts", discountId.toString())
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
        json.decodeFromString<UpdateSubscriptionDiscountError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionDiscountNotFoundError -> throw SubscriptionDiscountNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<UpdateSubscriptionDiscountResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("updateSubscriptionDiscount")
  public fun updateSubscriptionDiscountFuture(
    discountId: String,
    name: String? = null,
  ): CompletableFuture<UpdateSubscriptionDiscountResponse> = GlobalScope.future { updateSubscriptionDiscount(discountId, name) }


  /**
   * 구독 할인 보관
   *
   * 구독 할인을 보관합니다. 보관된 할인은 새로 붙일 수 없고, 이미 붙은 구독에서는 잔여 회차까지 적용됩니다.
   *
   * @param discountId
   * 구독 할인 아이디
   *
   * @throws ArchiveSubscriptionDiscountException
   */
  @JvmName("archiveSubscriptionDiscountSuspend")
  public suspend fun archiveSubscriptionDiscount(
    discountId: String,
  ): ArchiveSubscriptionDiscountResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("discounts", discountId.toString(), "archive")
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
        json.decodeFromString<ArchiveSubscriptionDiscountError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionDiscountNotFoundError -> throw SubscriptionDiscountNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ArchiveSubscriptionDiscountResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("archiveSubscriptionDiscount")
  public fun archiveSubscriptionDiscountFuture(
    discountId: String,
  ): CompletableFuture<ArchiveSubscriptionDiscountResponse> = GlobalScope.future { archiveSubscriptionDiscount(discountId) }


  /**
   * 구독 할인 보관 해제
   *
   * 보관된 구독 할인의 보관을 해제해 다시 구독에 붙일 수 있게 합니다.
   *
   * @param discountId
   * 구독 할인 아이디
   *
   * @throws UnarchiveSubscriptionDiscountException
   */
  @JvmName("unarchiveSubscriptionDiscountSuspend")
  public suspend fun unarchiveSubscriptionDiscount(
    discountId: String,
  ): UnarchiveSubscriptionDiscountResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("discounts", discountId.toString(), "unarchive")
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
        json.decodeFromString<UnarchiveSubscriptionDiscountError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionDiscountNotFoundError -> throw SubscriptionDiscountNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<UnarchiveSubscriptionDiscountResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("unarchiveSubscriptionDiscount")
  public fun unarchiveSubscriptionDiscountFuture(
    discountId: String,
  ): CompletableFuture<UnarchiveSubscriptionDiscountResponse> = GlobalScope.future { unarchiveSubscriptionDiscount(discountId) }

  override fun close() {
    client.close()
  }
}

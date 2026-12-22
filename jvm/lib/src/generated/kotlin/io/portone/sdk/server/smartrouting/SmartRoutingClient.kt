package io.portone.sdk.server.smartrouting

import io.ktor.client.HttpClient
import io.ktor.client.call.body
import io.ktor.client.engine.okhttp.OkHttp
import io.ktor.client.plugins.HttpTimeout
import io.ktor.client.request.`get`
import io.ktor.client.request.accept
import io.ktor.client.request.delete
import io.ktor.client.request.headers
import io.ktor.client.request.put
import io.ktor.client.request.setBody
import io.ktor.http.ContentType
import io.ktor.http.HttpHeaders
import io.ktor.http.appendPathSegments
import io.ktor.http.contentType
import io.ktor.http.userAgent
import io.portone.sdk.server.USER_AGENT
import io.portone.sdk.server.appendApiPathSegments
import io.portone.sdk.server.common.PgProvider
import io.portone.sdk.server.errors.DeleteSmartRoutingAvoidedPgProviderError
import io.portone.sdk.server.errors.DeleteSmartRoutingAvoidedPgProviderException
import io.portone.sdk.server.errors.ForbiddenError
import io.portone.sdk.server.errors.ForbiddenException
import io.portone.sdk.server.errors.GetSmartRoutingAvoidedPgProvidersError
import io.portone.sdk.server.errors.GetSmartRoutingAvoidedPgProvidersException
import io.portone.sdk.server.errors.InvalidRequestError
import io.portone.sdk.server.errors.InvalidRequestException
import io.portone.sdk.server.errors.SetSmartRoutingAvoidedPgProviderError
import io.portone.sdk.server.errors.SetSmartRoutingAvoidedPgProviderException
import io.portone.sdk.server.errors.UnauthorizedError
import io.portone.sdk.server.errors.UnauthorizedException
import io.portone.sdk.server.errors.UnknownException
import io.portone.sdk.server.smartrouting.DeleteSmartRoutingAvoidedPgProviderResponse
import io.portone.sdk.server.smartrouting.GetSmartRoutingAvoidedPgProvidersResponse
import io.portone.sdk.server.smartrouting.SetSmartRoutingAvoidedPgProviderBody
import io.portone.sdk.server.smartrouting.SetSmartRoutingAvoidedPgProviderResponse
import java.io.Closeable
import java.time.Instant
import java.util.concurrent.CompletableFuture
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
public class SmartRoutingClient(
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
   * 스마트 라우팅 제외 PG사 다건 조회
   *
   * 현재 적용 중인 스마트 라우팅 제외 PG사를 조회합니다. 제외 만료 시점이 지난 PG사는 포함하지 않습니다.
   *
   * 대표 상점의 인증 정보로만 호출할 수 있습니다.
   *
   *
   *
   * @throws GetSmartRoutingAvoidedPgProvidersException
   */
  @JvmName("getSmartRoutingAvoidedPgProvidersSuspend")
  public suspend fun getSmartRoutingAvoidedPgProviders(
  ): GetSmartRoutingAvoidedPgProvidersResponse {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("smart-routing", "avoided-pg-providers")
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
        json.decodeFromString<GetSmartRoutingAvoidedPgProvidersError.Recognized>(httpBody)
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
      json.decodeFromString<GetSmartRoutingAvoidedPgProvidersResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSmartRoutingAvoidedPgProviders")
  public fun getSmartRoutingAvoidedPgProvidersFuture(
  ): CompletableFuture<GetSmartRoutingAvoidedPgProvidersResponse> = GlobalScope.future { getSmartRoutingAvoidedPgProviders() }


  /**
   * 스마트 라우팅 제외 PG사 등록
   *
   * 스마트 라우팅 그룹으로 요청한 결제에서 지정한 PG사를 제외하도록 등록합니다. 고객사의 모든 상점에 적용되며, 이미 등록된 PG사를 다시 등록하면 제외 만료 시점을 입력한 값으로 교체합니다.
   *
   * 그룹 내 모든 채널이 제외 대상이면 제외하지 않습니다.
   *
   * 대표 상점의 인증 정보로만 호출할 수 있습니다.
   *
   * @param pgProvider
   * PG사
   * @param until
   * 제외 만료 시점
   *
   * 현재보다 이후 시점이어야 합니다. 값을 입력하지 않으면 해제할 때까지 제외합니다.
   *
   * @throws SetSmartRoutingAvoidedPgProviderException
   */
  @JvmName("setSmartRoutingAvoidedPgProviderSuspend")
  public suspend fun setSmartRoutingAvoidedPgProvider(
    pgProvider: PgProvider,
    until: Instant? = null,
  ): SetSmartRoutingAvoidedPgProviderResponse {
    val requestBody = SetSmartRoutingAvoidedPgProviderBody(
      until = until,
    )
    val httpResponse = client.put(apiBase) {
      url {
        this.appendApiPathSegments("smart-routing", "avoided-pg-providers", pgProvider.value)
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
        json.decodeFromString<SetSmartRoutingAvoidedPgProviderError.Recognized>(httpBody)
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
      json.decodeFromString<SetSmartRoutingAvoidedPgProviderResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("setSmartRoutingAvoidedPgProvider")
  public fun setSmartRoutingAvoidedPgProviderFuture(
    pgProvider: PgProvider,
    until: Instant? = null,
  ): CompletableFuture<SetSmartRoutingAvoidedPgProviderResponse> = GlobalScope.future { setSmartRoutingAvoidedPgProvider(pgProvider, until) }


  /**
   * 스마트 라우팅 제외 PG사 해제
   *
   * 스마트 라우팅 제외 PG사를 해제합니다. 등록되어 있지 않은 PG사를 해제해도 성공합니다.
   *
   * 대표 상점의 인증 정보로만 호출할 수 있습니다.
   *
   * @param pgProvider
   * PG사
   *
   * @throws DeleteSmartRoutingAvoidedPgProviderException
   */
  @JvmName("deleteSmartRoutingAvoidedPgProviderSuspend")
  public suspend fun deleteSmartRoutingAvoidedPgProvider(
    pgProvider: PgProvider,
  ): DeleteSmartRoutingAvoidedPgProviderResponse {
    val httpResponse = client.delete(apiBase) {
      url {
        this.appendApiPathSegments("smart-routing", "avoided-pg-providers", pgProvider.value)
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
        json.decodeFromString<DeleteSmartRoutingAvoidedPgProviderError.Recognized>(httpBody)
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
      json.decodeFromString<DeleteSmartRoutingAvoidedPgProviderResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("deleteSmartRoutingAvoidedPgProvider")
  public fun deleteSmartRoutingAvoidedPgProviderFuture(
    pgProvider: PgProvider,
  ): CompletableFuture<DeleteSmartRoutingAvoidedPgProviderResponse> = GlobalScope.future { deleteSmartRoutingAvoidedPgProvider(pgProvider) }

  override fun close() {
    client.close()
  }
}

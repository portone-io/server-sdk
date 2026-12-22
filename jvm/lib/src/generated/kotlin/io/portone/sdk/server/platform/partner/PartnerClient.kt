package io.portone.sdk.server.platform.partner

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
import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.errors.ArchivePlatformPartnerError
import io.portone.sdk.server.errors.ArchivePlatformPartnerException
import io.portone.sdk.server.errors.ConnectBulkPartnerCounterpartyError
import io.portone.sdk.server.errors.ConnectBulkPartnerCounterpartyException
import io.portone.sdk.server.errors.ConnectPartnerCounterpartyError
import io.portone.sdk.server.errors.ConnectPartnerCounterpartyException
import io.portone.sdk.server.errors.CreatePlatformPartnerError
import io.portone.sdk.server.errors.CreatePlatformPartnerException
import io.portone.sdk.server.errors.CreatePlatformPartnersError
import io.portone.sdk.server.errors.CreatePlatformPartnersException
import io.portone.sdk.server.errors.DisconnectBulkPartnerCounterpartyError
import io.portone.sdk.server.errors.DisconnectBulkPartnerCounterpartyException
import io.portone.sdk.server.errors.DisconnectPartnerCounterpartyError
import io.portone.sdk.server.errors.DisconnectPartnerCounterpartyException
import io.portone.sdk.server.errors.ForbiddenError
import io.portone.sdk.server.errors.ForbiddenException
import io.portone.sdk.server.errors.GetPlatformPartnerError
import io.portone.sdk.server.errors.GetPlatformPartnerException
import io.portone.sdk.server.errors.GetPlatformPartnersError
import io.portone.sdk.server.errors.GetPlatformPartnersException
import io.portone.sdk.server.errors.InvalidRequestError
import io.portone.sdk.server.errors.InvalidRequestException
import io.portone.sdk.server.errors.PlatformAccountVerificationAlreadyUsedError
import io.portone.sdk.server.errors.PlatformAccountVerificationAlreadyUsedException
import io.portone.sdk.server.errors.PlatformAccountVerificationFailedError
import io.portone.sdk.server.errors.PlatformAccountVerificationFailedException
import io.portone.sdk.server.errors.PlatformAccountVerificationNotFoundError
import io.portone.sdk.server.errors.PlatformAccountVerificationNotFoundException
import io.portone.sdk.server.errors.PlatformArchivedPartnerError
import io.portone.sdk.server.errors.PlatformArchivedPartnerException
import io.portone.sdk.server.errors.PlatformArchivedPartnerNtsNotAllowedError
import io.portone.sdk.server.errors.PlatformArchivedPartnerNtsNotAllowedException
import io.portone.sdk.server.errors.PlatformBtxNotEnabledError
import io.portone.sdk.server.errors.PlatformBtxNotEnabledException
import io.portone.sdk.server.errors.PlatformCannotArchiveScheduledPartnerError
import io.portone.sdk.server.errors.PlatformCannotArchiveScheduledPartnerException
import io.portone.sdk.server.errors.PlatformCompanyVerificationAlreadyUsedError
import io.portone.sdk.server.errors.PlatformCompanyVerificationAlreadyUsedException
import io.portone.sdk.server.errors.PlatformContractNotFoundError
import io.portone.sdk.server.errors.PlatformContractNotFoundException
import io.portone.sdk.server.errors.PlatformContractsNotFoundError
import io.portone.sdk.server.errors.PlatformContractsNotFoundException
import io.portone.sdk.server.errors.PlatformCounterpartyNotConnectableStatusError
import io.portone.sdk.server.errors.PlatformCounterpartyNotConnectableStatusException
import io.portone.sdk.server.errors.PlatformCounterpartyNotConnectedError
import io.portone.sdk.server.errors.PlatformCounterpartyNotConnectedException
import io.portone.sdk.server.errors.PlatformCounterpartyOngoingTaxInvoiceExistsError
import io.portone.sdk.server.errors.PlatformCounterpartyOngoingTaxInvoiceExistsException
import io.portone.sdk.server.errors.PlatformCurrencyNotSupportedError
import io.portone.sdk.server.errors.PlatformCurrencyNotSupportedException
import io.portone.sdk.server.errors.PlatformExternalApiFailedError
import io.portone.sdk.server.errors.PlatformExternalApiFailedException
import io.portone.sdk.server.errors.PlatformInsufficientDataToChangePartnerTypeError
import io.portone.sdk.server.errors.PlatformInsufficientDataToChangePartnerTypeException
import io.portone.sdk.server.errors.PlatformMemberCompanyConnectedPartnerBrnUnchangeableError
import io.portone.sdk.server.errors.PlatformMemberCompanyConnectedPartnerBrnUnchangeableException
import io.portone.sdk.server.errors.PlatformMemberCompanyConnectedPartnerTypeUnchangeableError
import io.portone.sdk.server.errors.PlatformMemberCompanyConnectedPartnerTypeUnchangeableException
import io.portone.sdk.server.errors.PlatformNotEnabledError
import io.portone.sdk.server.errors.PlatformNotEnabledException
import io.portone.sdk.server.errors.PlatformOngoingTaxInvoiceExistsError
import io.portone.sdk.server.errors.PlatformOngoingTaxInvoiceExistsException
import io.portone.sdk.server.errors.PlatformPartnerIdAlreadyExistsError
import io.portone.sdk.server.errors.PlatformPartnerIdAlreadyExistsException
import io.portone.sdk.server.errors.PlatformPartnerIdsAlreadyExistError
import io.portone.sdk.server.errors.PlatformPartnerIdsAlreadyExistException
import io.portone.sdk.server.errors.PlatformPartnerIdsDuplicatedError
import io.portone.sdk.server.errors.PlatformPartnerIdsDuplicatedException
import io.portone.sdk.server.errors.PlatformPartnerNotFoundError
import io.portone.sdk.server.errors.PlatformPartnerNotFoundException
import io.portone.sdk.server.errors.PlatformPartnerPendingNtsOperationError
import io.portone.sdk.server.errors.PlatformPartnerPendingNtsOperationException
import io.portone.sdk.server.errors.PlatformPartnerScheduleExistsError
import io.portone.sdk.server.errors.PlatformPartnerScheduleExistsException
import io.portone.sdk.server.errors.PlatformPartnerTaxationTypeIsSimpleError
import io.portone.sdk.server.errors.PlatformPartnerTaxationTypeIsSimpleException
import io.portone.sdk.server.errors.PlatformPartnerTypeIsNotBusinessError
import io.portone.sdk.server.errors.PlatformPartnerTypeIsNotBusinessException
import io.portone.sdk.server.errors.PlatformTargetPartnerNotFoundError
import io.portone.sdk.server.errors.PlatformTargetPartnerNotFoundException
import io.portone.sdk.server.errors.PlatformUserDefinedPropertyNotFoundError
import io.portone.sdk.server.errors.PlatformUserDefinedPropertyNotFoundException
import io.portone.sdk.server.errors.RecoverPlatformPartnerError
import io.portone.sdk.server.errors.RecoverPlatformPartnerException
import io.portone.sdk.server.errors.UnauthorizedError
import io.portone.sdk.server.errors.UnauthorizedException
import io.portone.sdk.server.errors.UnknownException
import io.portone.sdk.server.errors.UpdatePlatformPartnerError
import io.portone.sdk.server.errors.UpdatePlatformPartnerException
import io.portone.sdk.server.platform.PlatformPartner
import io.portone.sdk.server.platform.PlatformPartnerFilterInput
import io.portone.sdk.server.platform.PlatformProperties
import io.portone.sdk.server.platform.UpdatePlatformPartnerBody
import io.portone.sdk.server.platform.UpdatePlatformPartnerBodyAccount
import io.portone.sdk.server.platform.UpdatePlatformPartnerBodyContact
import io.portone.sdk.server.platform.UpdatePlatformPartnerBodyType
import io.portone.sdk.server.platform.partner.ArchivePlatformPartnerResponse
import io.portone.sdk.server.platform.partner.ConnectBulkPartnerCounterpartyBody
import io.portone.sdk.server.platform.partner.ConnectBulkPartnerCounterpartyResponse
import io.portone.sdk.server.platform.partner.ConnectPartnerCounterpartyResponse
import io.portone.sdk.server.platform.partner.CreatePlatformPartnerBody
import io.portone.sdk.server.platform.partner.CreatePlatformPartnerBodyAccount
import io.portone.sdk.server.platform.partner.CreatePlatformPartnerBodyContact
import io.portone.sdk.server.platform.partner.CreatePlatformPartnerBodyType
import io.portone.sdk.server.platform.partner.CreatePlatformPartnerResponse
import io.portone.sdk.server.platform.partner.CreatePlatformPartnersBody
import io.portone.sdk.server.platform.partner.CreatePlatformPartnersResponse
import io.portone.sdk.server.platform.partner.DisconnectBulkPartnerCounterpartyBody
import io.portone.sdk.server.platform.partner.DisconnectBulkPartnerCounterpartyResponse
import io.portone.sdk.server.platform.partner.DisconnectPartnerCounterpartyResponse
import io.portone.sdk.server.platform.partner.GetPlatformPartnersBody
import io.portone.sdk.server.platform.partner.GetPlatformPartnersResponse
import io.portone.sdk.server.platform.partner.RecoverPlatformPartnerResponse
import io.portone.sdk.server.platform.partner.UpdatePlatformPartnerResponse
import java.io.Closeable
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
public class PartnerClient(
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
   * 파트너 다건 생성
   *
   * 새로운 파트너를 다건 생성합니다.
   *
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   * @param partners
   * 생성할 파트너 리스트 정보
   *
   * @throws CreatePlatformPartnersException
   */
  @JvmName("createPlatformPartnersSuspend")
  public suspend fun createPlatformPartners(
    test: Boolean? = null,
    partners: List<CreatePlatformPartnerBody>,
  ): CreatePlatformPartnersResponse {
    val requestBody = CreatePlatformPartnersBody(
      partners = partners,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("platform", "partners", "batch")
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<CreatePlatformPartnersError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformContractsNotFoundError -> throw PlatformContractsNotFoundException(httpBodyDecoded)
        is PlatformCurrencyNotSupportedError -> throw PlatformCurrencyNotSupportedException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformPartnerIdsAlreadyExistError -> throw PlatformPartnerIdsAlreadyExistException(httpBodyDecoded)
        is PlatformPartnerIdsDuplicatedError -> throw PlatformPartnerIdsDuplicatedException(httpBodyDecoded)
        is PlatformUserDefinedPropertyNotFoundError -> throw PlatformUserDefinedPropertyNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<CreatePlatformPartnersResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("createPlatformPartners")
  public fun createPlatformPartnersFuture(
    test: Boolean? = null,
    partners: List<CreatePlatformPartnerBody>,
  ): CompletableFuture<CreatePlatformPartnersResponse> = GlobalScope.future { createPlatformPartners(test, partners) }


  /**
   * 파트너 거래처 연동
   *
   * 파트너를 거래처에 연동합니다. 팝빌 자동 가입이 진행되니 거래처 연동 전 파트너에게 안내가 필요합니다.
   *
   * @param id
   * 파트너 아이디
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   *
   * @throws ConnectPartnerCounterpartyException
   */
  @JvmName("connectPartnerCounterpartySuspend")
  public suspend fun connectPartnerCounterparty(
    id: String,
    test: Boolean? = null,
  ): ConnectPartnerCounterpartyResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("platform", "partners", "counterparty-connect", id.toString())
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<ConnectPartnerCounterpartyError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformArchivedPartnerError -> throw PlatformArchivedPartnerException(httpBodyDecoded)
        is PlatformArchivedPartnerNtsNotAllowedError -> throw PlatformArchivedPartnerNtsNotAllowedException(httpBodyDecoded)
        is PlatformBtxNotEnabledError -> throw PlatformBtxNotEnabledException(httpBodyDecoded)
        is PlatformCounterpartyNotConnectableStatusError -> throw PlatformCounterpartyNotConnectableStatusException(httpBodyDecoded)
        is PlatformExternalApiFailedError -> throw PlatformExternalApiFailedException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformPartnerNotFoundError -> throw PlatformPartnerNotFoundException(httpBodyDecoded)
        is PlatformPartnerScheduleExistsError -> throw PlatformPartnerScheduleExistsException(httpBodyDecoded)
        is PlatformPartnerTaxationTypeIsSimpleError -> throw PlatformPartnerTaxationTypeIsSimpleException(httpBodyDecoded)
        is PlatformPartnerTypeIsNotBusinessError -> throw PlatformPartnerTypeIsNotBusinessException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ConnectPartnerCounterpartyResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("connectPartnerCounterparty")
  public fun connectPartnerCounterpartyFuture(
    id: String,
    test: Boolean? = null,
  ): CompletableFuture<ConnectPartnerCounterpartyResponse> = GlobalScope.future { connectPartnerCounterparty(id, test) }


  /**
   * 파트너 일괄 거래처 연동
   *
   * 파트너들을 일괄 거래처 연동합니다. 팝빌 자동 가입이 진행되니 거래처 연동 전 파트너에게 안내가 필요합니다.
   *
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   * @param filter
   * 일괄 거래처 연동할 파트너 조건 필터
   *
   * @throws ConnectBulkPartnerCounterpartyException
   */
  @JvmName("connectBulkPartnerCounterpartySuspend")
  public suspend fun connectBulkPartnerCounterparty(
    test: Boolean? = null,
    filter: PlatformPartnerFilterInput? = null,
  ): ConnectBulkPartnerCounterpartyResponse {
    val requestBody = ConnectBulkPartnerCounterpartyBody(
      filter = filter,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("platform", "partners", "counterparty-connect")
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<ConnectBulkPartnerCounterpartyError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformBtxNotEnabledError -> throw PlatformBtxNotEnabledException(httpBodyDecoded)
        is PlatformExternalApiFailedError -> throw PlatformExternalApiFailedException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformPartnerNotFoundError -> throw PlatformPartnerNotFoundException(httpBodyDecoded)
        is PlatformTargetPartnerNotFoundError -> throw PlatformTargetPartnerNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ConnectBulkPartnerCounterpartyResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("connectBulkPartnerCounterparty")
  public fun connectBulkPartnerCounterpartyFuture(
    test: Boolean? = null,
    filter: PlatformPartnerFilterInput? = null,
  ): CompletableFuture<ConnectBulkPartnerCounterpartyResponse> = GlobalScope.future { connectBulkPartnerCounterparty(test, filter) }


  /**
   * 파트너 거래처 연동 해제
   *
   * 파트너를 거래처 연동 해제합니다.
   *
   * @param id
   * 파트너 아이디
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   *
   * @throws DisconnectPartnerCounterpartyException
   */
  @JvmName("disconnectPartnerCounterpartySuspend")
  public suspend fun disconnectPartnerCounterparty(
    id: String,
    test: Boolean? = null,
  ): DisconnectPartnerCounterpartyResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("platform", "partners", "counterparty-disconnect", id.toString())
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<DisconnectPartnerCounterpartyError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformArchivedPartnerNtsNotAllowedError -> throw PlatformArchivedPartnerNtsNotAllowedException(httpBodyDecoded)
        is PlatformBtxNotEnabledError -> throw PlatformBtxNotEnabledException(httpBodyDecoded)
        is PlatformCounterpartyNotConnectedError -> throw PlatformCounterpartyNotConnectedException(httpBodyDecoded)
        is PlatformExternalApiFailedError -> throw PlatformExternalApiFailedException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformOngoingTaxInvoiceExistsError -> throw PlatformOngoingTaxInvoiceExistsException(httpBodyDecoded)
        is PlatformPartnerNotFoundError -> throw PlatformPartnerNotFoundException(httpBodyDecoded)
        is PlatformPartnerTaxationTypeIsSimpleError -> throw PlatformPartnerTaxationTypeIsSimpleException(httpBodyDecoded)
        is PlatformPartnerTypeIsNotBusinessError -> throw PlatformPartnerTypeIsNotBusinessException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<DisconnectPartnerCounterpartyResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("disconnectPartnerCounterparty")
  public fun disconnectPartnerCounterpartyFuture(
    id: String,
    test: Boolean? = null,
  ): CompletableFuture<DisconnectPartnerCounterpartyResponse> = GlobalScope.future { disconnectPartnerCounterparty(id, test) }


  /**
   * 파트너 일괄 거래처 연동 해제
   *
   * 파트너들을 일괄 거래처 연동 해제합니다.
   *
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   * @param filter
   * 일괄 거래처 연동 해제할 파트너 조건 필터
   *
   * @throws DisconnectBulkPartnerCounterpartyException
   */
  @JvmName("disconnectBulkPartnerCounterpartySuspend")
  public suspend fun disconnectBulkPartnerCounterparty(
    test: Boolean? = null,
    filter: PlatformPartnerFilterInput? = null,
  ): DisconnectBulkPartnerCounterpartyResponse {
    val requestBody = DisconnectBulkPartnerCounterpartyBody(
      filter = filter,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("platform", "partners", "counterparty-disconnect")
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<DisconnectBulkPartnerCounterpartyError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformBtxNotEnabledError -> throw PlatformBtxNotEnabledException(httpBodyDecoded)
        is PlatformExternalApiFailedError -> throw PlatformExternalApiFailedException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformPartnerNotFoundError -> throw PlatformPartnerNotFoundException(httpBodyDecoded)
        is PlatformTargetPartnerNotFoundError -> throw PlatformTargetPartnerNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<DisconnectBulkPartnerCounterpartyResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("disconnectBulkPartnerCounterparty")
  public fun disconnectBulkPartnerCounterpartyFuture(
    test: Boolean? = null,
    filter: PlatformPartnerFilterInput? = null,
  ): CompletableFuture<DisconnectBulkPartnerCounterpartyResponse> = GlobalScope.future { disconnectBulkPartnerCounterparty(test, filter) }


  /**
   * 파트너 보관
   *
   * 주어진 아이디에 대응되는 파트너를 보관합니다.
   *
   * @param id
   * 파트너 아이디
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   *
   * @throws ArchivePlatformPartnerException
   */
  @JvmName("archivePlatformPartnerSuspend")
  public suspend fun archivePlatformPartner(
    id: String,
    test: Boolean? = null,
  ): ArchivePlatformPartnerResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("platform", "partners", id.toString(), "archive")
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<ArchivePlatformPartnerError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformCannotArchiveScheduledPartnerError -> throw PlatformCannotArchiveScheduledPartnerException(httpBodyDecoded)
        is PlatformCounterpartyOngoingTaxInvoiceExistsError -> throw PlatformCounterpartyOngoingTaxInvoiceExistsException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformPartnerNotFoundError -> throw PlatformPartnerNotFoundException(httpBodyDecoded)
        is PlatformPartnerPendingNtsOperationError -> throw PlatformPartnerPendingNtsOperationException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ArchivePlatformPartnerResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("archivePlatformPartner")
  public fun archivePlatformPartnerFuture(
    id: String,
    test: Boolean? = null,
  ): CompletableFuture<ArchivePlatformPartnerResponse> = GlobalScope.future { archivePlatformPartner(id, test) }


  /**
   * 파트너 복원
   *
   * 주어진 아이디에 대응되는 파트너를 복원합니다.
   *
   * @param id
   * 파트너 아이디
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   *
   * @throws RecoverPlatformPartnerException
   */
  @JvmName("recoverPlatformPartnerSuspend")
  public suspend fun recoverPlatformPartner(
    id: String,
    test: Boolean? = null,
  ): RecoverPlatformPartnerResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("platform", "partners", id.toString(), "recover")
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<RecoverPlatformPartnerError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformPartnerNotFoundError -> throw PlatformPartnerNotFoundException(httpBodyDecoded)
        is PlatformPartnerPendingNtsOperationError -> throw PlatformPartnerPendingNtsOperationException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<RecoverPlatformPartnerResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("recoverPlatformPartner")
  public fun recoverPlatformPartnerFuture(
    id: String,
    test: Boolean? = null,
  ): CompletableFuture<RecoverPlatformPartnerResponse> = GlobalScope.future { recoverPlatformPartner(id, test) }


  /**
   * 파트너 조회
   *
   * 파트너 객체를 조회합니다.
   *
   * @param id
   * 조회하고 싶은 파트너 아이디
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   *
   * @throws GetPlatformPartnerException
   */
  @JvmName("getPlatformPartnerSuspend")
  public suspend fun getPlatformPartner(
    id: String,
    test: Boolean? = null,
  ): PlatformPartner {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("platform", "partners", id.toString())
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<GetPlatformPartnerError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformPartnerNotFoundError -> throw PlatformPartnerNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<PlatformPartner>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getPlatformPartner")
  public fun getPlatformPartnerFuture(
    id: String,
    test: Boolean? = null,
  ): CompletableFuture<PlatformPartner> = GlobalScope.future { getPlatformPartner(id, test) }


  /**
   * 파트너 수정
   *
   * 주어진 아이디에 대응되는 파트너 정보를 업데이트합니다.
   *
   * @param id
   * 업데이트할 파트너 아이디
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   * @param name
   * 파트너 법인명 혹은 이름
   * @param contact
   * 파트너 담당자 연락 정보
   * @param account
   * 정산 계좌
   * @param defaultContractId
   * 파트너에 설정된 기본 계약 아이디
   * @param memo
   * 파트너에 대한 메모
   * @param tags
   * 파트너의 태그 리스트
   * @param type
   * 파트너 유형별 정보
   * @param userDefinedProperties
   * 사용자 정의 속성
   *
   * @throws UpdatePlatformPartnerException
   */
  @JvmName("updatePlatformPartnerSuspend")
  public suspend fun updatePlatformPartner(
    id: String,
    test: Boolean? = null,
    name: String? = null,
    contact: UpdatePlatformPartnerBodyContact? = null,
    account: UpdatePlatformPartnerBodyAccount? = null,
    defaultContractId: String? = null,
    memo: String? = null,
    tags: List<String>? = null,
    type: UpdatePlatformPartnerBodyType? = null,
    userDefinedProperties: PlatformProperties? = null,
  ): UpdatePlatformPartnerResponse {
    val requestBody = UpdatePlatformPartnerBody(
      name = name,
      contact = contact,
      account = account,
      defaultContractId = defaultContractId,
      memo = memo,
      tags = tags,
      type = type,
      userDefinedProperties = userDefinedProperties,
    )
    val httpResponse = client.patch(apiBase) {
      url {
        this.appendApiPathSegments("platform", "partners", id.toString())
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<UpdatePlatformPartnerError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformAccountVerificationAlreadyUsedError -> throw PlatformAccountVerificationAlreadyUsedException(httpBodyDecoded)
        is PlatformAccountVerificationFailedError -> throw PlatformAccountVerificationFailedException(httpBodyDecoded)
        is PlatformAccountVerificationNotFoundError -> throw PlatformAccountVerificationNotFoundException(httpBodyDecoded)
        is PlatformArchivedPartnerError -> throw PlatformArchivedPartnerException(httpBodyDecoded)
        is PlatformCompanyVerificationAlreadyUsedError -> throw PlatformCompanyVerificationAlreadyUsedException(httpBodyDecoded)
        is PlatformContractNotFoundError -> throw PlatformContractNotFoundException(httpBodyDecoded)
        is PlatformInsufficientDataToChangePartnerTypeError -> throw PlatformInsufficientDataToChangePartnerTypeException(httpBodyDecoded)
        is PlatformMemberCompanyConnectedPartnerBrnUnchangeableError -> throw PlatformMemberCompanyConnectedPartnerBrnUnchangeableException(httpBodyDecoded)
        is PlatformMemberCompanyConnectedPartnerTypeUnchangeableError -> throw PlatformMemberCompanyConnectedPartnerTypeUnchangeableException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformPartnerNotFoundError -> throw PlatformPartnerNotFoundException(httpBodyDecoded)
        is PlatformUserDefinedPropertyNotFoundError -> throw PlatformUserDefinedPropertyNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<UpdatePlatformPartnerResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("updatePlatformPartner")
  public fun updatePlatformPartnerFuture(
    id: String,
    test: Boolean? = null,
    name: String? = null,
    contact: UpdatePlatformPartnerBodyContact? = null,
    account: UpdatePlatformPartnerBodyAccount? = null,
    defaultContractId: String? = null,
    memo: String? = null,
    tags: List<String>? = null,
    type: UpdatePlatformPartnerBodyType? = null,
    userDefinedProperties: PlatformProperties? = null,
  ): CompletableFuture<UpdatePlatformPartnerResponse> = GlobalScope.future { updatePlatformPartner(id, test, name, contact, account, defaultContractId, memo, tags, type, userDefinedProperties) }


  /**
   * 파트너 다건 조회
   *
   * 여러 파트너를 조회합니다.
   *
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   * @param page
   * 요청할 페이지 정보
   * @param filter
   * 조회할 파트너 조건 필터
   *
   * @throws GetPlatformPartnersException
   */
  @JvmName("getPlatformPartnersSuspend")
  public suspend fun getPlatformPartners(
    test: Boolean? = null,
    page: PageInput? = null,
    filter: PlatformPartnerFilterInput? = null,
  ): GetPlatformPartnersResponse {
    val requestBody = GetPlatformPartnersBody(
      page = page,
      filter = filter,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("platform", "partners")
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<GetPlatformPartnersError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetPlatformPartnersResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getPlatformPartners")
  public fun getPlatformPartnersFuture(
    test: Boolean? = null,
    page: PageInput? = null,
    filter: PlatformPartnerFilterInput? = null,
  ): CompletableFuture<GetPlatformPartnersResponse> = GlobalScope.future { getPlatformPartners(test, page, filter) }


  /**
   * 파트너 생성
   *
   * 새로운 파트너를 생성합니다.
   *
   * @param test
   * 테스트 모드 여부
   *
   * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
   * @param id
   * 파트너에 부여할 고유 아이디
   *
   * 고객사 서버에 등록된 파트너 지칭 아이디와 동일하게 설정하는 것을 권장합니다. 명시하지 않는 경우 포트원이 임의의 아이디를 발급해드립니다.
   * @param name
   * 파트너 법인명 혹은 이름
   * @param contact
   * 파트너 담당자 연락 정보
   * @param account
   * 정산 계좌
   *
   * 파트너의 사업자등록번호가 존재하는 경우 명시합니다. 별도로 검증하지는 않으며, 번호와 기호 모두 입력 가능합니다.
   * @param defaultContractId
   * 기본 계약 아이디
   *
   * 이미 존재하는 계약 아이디를 등록해야 합니다.
   * @param memo
   * 파트너에 대한 메모
   *
   * 총 256자까지 입력할 수 있습니다.
   * @param tags
   * 파트너에 부여할 태그 리스트
   *
   * 최대 10개까지 입력할 수 있습니다.
   * @param type
   * 파트너 유형별 추가 정보
   *
   * 사업자/원천징수 대상자 중 추가할 파트너의 유형에 따른 정보를 입력해야 합니다.
   * @param userDefinedProperties
   * 사용자 정의 속성
   *
   * @throws CreatePlatformPartnerException
   */
  @JvmName("createPlatformPartnerSuspend")
  public suspend fun createPlatformPartner(
    test: Boolean? = null,
    id: String? = null,
    name: String,
    contact: CreatePlatformPartnerBodyContact,
    account: CreatePlatformPartnerBodyAccount,
    defaultContractId: String,
    memo: String? = null,
    tags: List<String>,
    type: CreatePlatformPartnerBodyType,
    userDefinedProperties: PlatformProperties? = null,
  ): CreatePlatformPartnerResponse {
    val requestBody = CreatePlatformPartnerBody(
      id = id,
      name = name,
      contact = contact,
      account = account,
      defaultContractId = defaultContractId,
      memo = memo,
      tags = tags,
      type = type,
      userDefinedProperties = userDefinedProperties,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("platform", "partners")
        if (test != null) this.parameters.append("test", test.toString())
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
        json.decodeFromString<CreatePlatformPartnerError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is PlatformAccountVerificationAlreadyUsedError -> throw PlatformAccountVerificationAlreadyUsedException(httpBodyDecoded)
        is PlatformAccountVerificationFailedError -> throw PlatformAccountVerificationFailedException(httpBodyDecoded)
        is PlatformAccountVerificationNotFoundError -> throw PlatformAccountVerificationNotFoundException(httpBodyDecoded)
        is PlatformCompanyVerificationAlreadyUsedError -> throw PlatformCompanyVerificationAlreadyUsedException(httpBodyDecoded)
        is PlatformContractNotFoundError -> throw PlatformContractNotFoundException(httpBodyDecoded)
        is PlatformCurrencyNotSupportedError -> throw PlatformCurrencyNotSupportedException(httpBodyDecoded)
        is PlatformNotEnabledError -> throw PlatformNotEnabledException(httpBodyDecoded)
        is PlatformPartnerIdAlreadyExistsError -> throw PlatformPartnerIdAlreadyExistsException(httpBodyDecoded)
        is PlatformUserDefinedPropertyNotFoundError -> throw PlatformUserDefinedPropertyNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<CreatePlatformPartnerResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("createPlatformPartner")
  public fun createPlatformPartnerFuture(
    test: Boolean? = null,
    id: String? = null,
    name: String,
    contact: CreatePlatformPartnerBodyContact,
    account: CreatePlatformPartnerBodyAccount,
    defaultContractId: String,
    memo: String? = null,
    tags: List<String>,
    type: CreatePlatformPartnerBodyType,
    userDefinedProperties: PlatformProperties? = null,
  ): CompletableFuture<CreatePlatformPartnerResponse> = GlobalScope.future { createPlatformPartner(test, id, name, contact, account, defaultContractId, memo, tags, type, userDefinedProperties) }

  override fun close() {
    client.close()
  }
}

package io.portone.sdk.server.subscription.invoiceemailtemplate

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
import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.common.SubscriptionInvoiceEmailEventType
import io.portone.sdk.server.errors.ActivateSubscriptionInvoiceEmailTemplateError
import io.portone.sdk.server.errors.ActivateSubscriptionInvoiceEmailTemplateException
import io.portone.sdk.server.errors.CreateSubscriptionInvoiceEmailTemplateError
import io.portone.sdk.server.errors.CreateSubscriptionInvoiceEmailTemplateException
import io.portone.sdk.server.errors.DeactivateSubscriptionInvoiceEmailTemplateError
import io.portone.sdk.server.errors.DeactivateSubscriptionInvoiceEmailTemplateException
import io.portone.sdk.server.errors.DeleteSubscriptionInvoiceEmailTemplateError
import io.portone.sdk.server.errors.DeleteSubscriptionInvoiceEmailTemplateException
import io.portone.sdk.server.errors.ForbiddenError
import io.portone.sdk.server.errors.ForbiddenException
import io.portone.sdk.server.errors.GetSubscriptionInvoiceEmailTemplateError
import io.portone.sdk.server.errors.GetSubscriptionInvoiceEmailTemplateException
import io.portone.sdk.server.errors.GetSubscriptionInvoiceEmailTemplatesError
import io.portone.sdk.server.errors.GetSubscriptionInvoiceEmailTemplatesException
import io.portone.sdk.server.errors.InvalidRequestError
import io.portone.sdk.server.errors.InvalidRequestException
import io.portone.sdk.server.errors.SubscriptionInvoiceEmailSenderDomainNotVerifiedError
import io.portone.sdk.server.errors.SubscriptionInvoiceEmailSenderDomainNotVerifiedException
import io.portone.sdk.server.errors.SubscriptionInvoiceEmailTemplateActiveError
import io.portone.sdk.server.errors.SubscriptionInvoiceEmailTemplateActiveException
import io.portone.sdk.server.errors.SubscriptionInvoiceEmailTemplateNameAlreadyExistsError
import io.portone.sdk.server.errors.SubscriptionInvoiceEmailTemplateNameAlreadyExistsException
import io.portone.sdk.server.errors.SubscriptionInvoiceEmailTemplateNotFoundError
import io.portone.sdk.server.errors.SubscriptionInvoiceEmailTemplateNotFoundException
import io.portone.sdk.server.errors.UnauthorizedError
import io.portone.sdk.server.errors.UnauthorizedException
import io.portone.sdk.server.errors.UnknownException
import io.portone.sdk.server.errors.UpdateSubscriptionInvoiceEmailTemplateError
import io.portone.sdk.server.errors.UpdateSubscriptionInvoiceEmailTemplateException
import io.portone.sdk.server.subscription.invoiceemailtemplate.ActivateSubscriptionInvoiceEmailTemplateResponse
import io.portone.sdk.server.subscription.invoiceemailtemplate.CreateSubscriptionInvoiceEmailTemplateBody
import io.portone.sdk.server.subscription.invoiceemailtemplate.CreateSubscriptionInvoiceEmailTemplateResponse
import io.portone.sdk.server.subscription.invoiceemailtemplate.DeactivateSubscriptionInvoiceEmailTemplateResponse
import io.portone.sdk.server.subscription.invoiceemailtemplate.DeleteSubscriptionInvoiceEmailTemplateResponse
import io.portone.sdk.server.subscription.invoiceemailtemplate.GetSubscriptionInvoiceEmailTemplateResponse
import io.portone.sdk.server.subscription.invoiceemailtemplate.GetSubscriptionInvoiceEmailTemplatesBody
import io.portone.sdk.server.subscription.invoiceemailtemplate.GetSubscriptionInvoiceEmailTemplatesResponse
import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailFromEmail
import io.portone.sdk.server.subscription.invoiceemailtemplate.SubscriptionInvoiceEmailSenders
import io.portone.sdk.server.subscription.invoiceemailtemplate.UpdateSubscriptionInvoiceEmailTemplateBody
import io.portone.sdk.server.subscription.invoiceemailtemplate.UpdateSubscriptionInvoiceEmailTemplateBodySenders
import io.portone.sdk.server.subscription.invoiceemailtemplate.UpdateSubscriptionInvoiceEmailTemplateResponse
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
public class InvoiceEmailTemplateClient(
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
   * 인보이스 메일 템플릿 다건 조회
   *
   * 상점의 인보이스 메일 템플릿 리스트를 조회합니다.
   *
   * @param page
   * 페이지 정보
   *
   * @throws GetSubscriptionInvoiceEmailTemplatesException
   */
  @JvmName("getSubscriptionInvoiceEmailTemplatesSuspend")
  public suspend fun getSubscriptionInvoiceEmailTemplates(
    page: PageInput,
  ): GetSubscriptionInvoiceEmailTemplatesResponse {
    val requestBody = GetSubscriptionInvoiceEmailTemplatesBody(
      storeId = storeId,
      page = page,
    )
    val httpResponse = client.get(apiBase) {
      url {
        this.appendPathSegments("invoice-email-templates")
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
        json.decodeFromString<GetSubscriptionInvoiceEmailTemplatesError.Recognized>(httpBody)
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
      json.decodeFromString<GetSubscriptionInvoiceEmailTemplatesResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionInvoiceEmailTemplates")
  public fun getSubscriptionInvoiceEmailTemplatesFuture(
    page: PageInput,
  ): CompletableFuture<GetSubscriptionInvoiceEmailTemplatesResponse> = GlobalScope.future { getSubscriptionInvoiceEmailTemplates(page) }


  /**
   * 인보이스 메일 템플릿 생성
   *
   * 인보이스 메일 템플릿을 생성합니다. 생성한 템플릿은 비활성 상태입니다.
   *
   * @param name
   * 템플릿 이름
   * @param logoImageUrl
   * 로고 이미지 주소
   *
   * 메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다.
   * @param senders
   * 발신자 정보
   * @param fromEmail
   * 발신 이메일
   * @param events
   * 보낼 메일 유형
   *
   * @throws CreateSubscriptionInvoiceEmailTemplateException
   */
  @JvmName("createSubscriptionInvoiceEmailTemplateSuspend")
  public suspend fun createSubscriptionInvoiceEmailTemplate(
    name: String,
    logoImageUrl: String? = null,
    senders: SubscriptionInvoiceEmailSenders,
    fromEmail: SubscriptionInvoiceEmailFromEmail,
    events: List<SubscriptionInvoiceEmailEventType>,
  ): CreateSubscriptionInvoiceEmailTemplateResponse {
    val requestBody = CreateSubscriptionInvoiceEmailTemplateBody(
      storeId = storeId,
      name = name,
      logoImageUrl = logoImageUrl,
      senders = senders,
      fromEmail = fromEmail,
      events = events,
    )
    val httpResponse = client.post(apiBase) {
      url {
        this.appendPathSegments("invoice-email-templates")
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
        json.decodeFromString<CreateSubscriptionInvoiceEmailTemplateError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionInvoiceEmailTemplateNameAlreadyExistsError -> throw SubscriptionInvoiceEmailTemplateNameAlreadyExistsException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<CreateSubscriptionInvoiceEmailTemplateResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("createSubscriptionInvoiceEmailTemplate")
  public fun createSubscriptionInvoiceEmailTemplateFuture(
    name: String,
    logoImageUrl: String? = null,
    senders: SubscriptionInvoiceEmailSenders,
    fromEmail: SubscriptionInvoiceEmailFromEmail,
    events: List<SubscriptionInvoiceEmailEventType>,
  ): CompletableFuture<CreateSubscriptionInvoiceEmailTemplateResponse> = GlobalScope.future { createSubscriptionInvoiceEmailTemplate(name, logoImageUrl, senders, fromEmail, events) }


  /**
   * 인보이스 메일 템플릿 조회
   *
   * 주어진 아이디로 인보이스 메일 템플릿을 조회합니다.
   *
   * @param invoiceEmailTemplateId
   * 인보이스 메일 템플릿 아이디
   *
   * @throws GetSubscriptionInvoiceEmailTemplateException
   */
  @JvmName("getSubscriptionInvoiceEmailTemplateSuspend")
  public suspend fun getSubscriptionInvoiceEmailTemplate(
    invoiceEmailTemplateId: String,
  ): GetSubscriptionInvoiceEmailTemplateResponse {
    val httpResponse = client.get(apiBase) {
      url {
        this.appendApiPathSegments("invoice-email-templates", invoiceEmailTemplateId.toString())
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
        json.decodeFromString<GetSubscriptionInvoiceEmailTemplateError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionInvoiceEmailTemplateNotFoundError -> throw SubscriptionInvoiceEmailTemplateNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<GetSubscriptionInvoiceEmailTemplateResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("getSubscriptionInvoiceEmailTemplate")
  public fun getSubscriptionInvoiceEmailTemplateFuture(
    invoiceEmailTemplateId: String,
  ): CompletableFuture<GetSubscriptionInvoiceEmailTemplateResponse> = GlobalScope.future { getSubscriptionInvoiceEmailTemplate(invoiceEmailTemplateId) }


  /**
   * 인보이스 메일 템플릿 삭제
   *
   * 인보이스 메일 템플릿을 삭제합니다. 활성 템플릿은 비활성화한 뒤 삭제할 수 있습니다.
   *
   * @param invoiceEmailTemplateId
   * 인보이스 메일 템플릿 아이디
   *
   * @throws DeleteSubscriptionInvoiceEmailTemplateException
   */
  @JvmName("deleteSubscriptionInvoiceEmailTemplateSuspend")
  public suspend fun deleteSubscriptionInvoiceEmailTemplate(
    invoiceEmailTemplateId: String,
  ): DeleteSubscriptionInvoiceEmailTemplateResponse {
    val httpResponse = client.delete(apiBase) {
      url {
        this.appendApiPathSegments("invoice-email-templates", invoiceEmailTemplateId.toString())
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
        json.decodeFromString<DeleteSubscriptionInvoiceEmailTemplateError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionInvoiceEmailTemplateActiveError -> throw SubscriptionInvoiceEmailTemplateActiveException(httpBodyDecoded)
        is SubscriptionInvoiceEmailTemplateNotFoundError -> throw SubscriptionInvoiceEmailTemplateNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<DeleteSubscriptionInvoiceEmailTemplateResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("deleteSubscriptionInvoiceEmailTemplate")
  public fun deleteSubscriptionInvoiceEmailTemplateFuture(
    invoiceEmailTemplateId: String,
  ): CompletableFuture<DeleteSubscriptionInvoiceEmailTemplateResponse> = GlobalScope.future { deleteSubscriptionInvoiceEmailTemplate(invoiceEmailTemplateId) }


  /**
   * 인보이스 메일 템플릿 수정
   *
   * 인보이스 메일 템플릿을 수정합니다. 입력하지 않은 필드는 기존 값을 유지합니다. 활성 템플릿의 발신 이메일을 우리 회사 이메일로 바꾸려면 상점에 인증된 발신 도메인이 있어야 합니다.
   *
   * @param invoiceEmailTemplateId
   * 인보이스 메일 템플릿 아이디
   * @param name
   * 템플릿 이름
   * @param logoImageUrl
   * 로고 이미지 주소
   *
   * 메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다. null을 보내면 지웁니다.
   * @param senders
   * 발신자 정보
   * @param fromEmail
   * 발신 이메일
   *
   * 입력한 값으로 교체합니다.
   * @param events
   * 보낼 메일 유형
   *
   * 입력한 값으로 전체를 교체합니다.
   *
   * @throws UpdateSubscriptionInvoiceEmailTemplateException
   */
  @JvmName("updateSubscriptionInvoiceEmailTemplateSuspend")
  public suspend fun updateSubscriptionInvoiceEmailTemplate(
    invoiceEmailTemplateId: String,
    name: String? = null,
    logoImageUrl: String? = null,
    senders: UpdateSubscriptionInvoiceEmailTemplateBodySenders? = null,
    fromEmail: SubscriptionInvoiceEmailFromEmail? = null,
    events: List<SubscriptionInvoiceEmailEventType>? = null,
  ): UpdateSubscriptionInvoiceEmailTemplateResponse {
    val requestBody = UpdateSubscriptionInvoiceEmailTemplateBody(
      storeId = storeId,
      name = name,
      logoImageUrl = logoImageUrl,
      senders = senders,
      fromEmail = fromEmail,
      events = events,
    )
    val httpResponse = client.patch(apiBase) {
      url {
        this.appendApiPathSegments("invoice-email-templates", invoiceEmailTemplateId.toString())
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
        json.decodeFromString<UpdateSubscriptionInvoiceEmailTemplateError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionInvoiceEmailSenderDomainNotVerifiedError -> throw SubscriptionInvoiceEmailSenderDomainNotVerifiedException(httpBodyDecoded)
        is SubscriptionInvoiceEmailTemplateNameAlreadyExistsError -> throw SubscriptionInvoiceEmailTemplateNameAlreadyExistsException(httpBodyDecoded)
        is SubscriptionInvoiceEmailTemplateNotFoundError -> throw SubscriptionInvoiceEmailTemplateNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<UpdateSubscriptionInvoiceEmailTemplateResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("updateSubscriptionInvoiceEmailTemplate")
  public fun updateSubscriptionInvoiceEmailTemplateFuture(
    invoiceEmailTemplateId: String,
    name: String? = null,
    logoImageUrl: String? = null,
    senders: UpdateSubscriptionInvoiceEmailTemplateBodySenders? = null,
    fromEmail: SubscriptionInvoiceEmailFromEmail? = null,
    events: List<SubscriptionInvoiceEmailEventType>? = null,
  ): CompletableFuture<UpdateSubscriptionInvoiceEmailTemplateResponse> = GlobalScope.future { updateSubscriptionInvoiceEmailTemplate(invoiceEmailTemplateId, name, logoImageUrl, senders, fromEmail, events) }


  /**
   * 인보이스 메일 템플릿 활성화
   *
   * 템플릿을 활성화합니다. 상점의 다른 활성 템플릿은 비활성화됩니다. 발신 이메일이 우리 회사 이메일인 템플릿은 상점에 인증된 발신 도메인이 있어야 활성화할 수 있습니다.
   *
   * @param invoiceEmailTemplateId
   * 인보이스 메일 템플릿 아이디
   *
   * @throws ActivateSubscriptionInvoiceEmailTemplateException
   */
  @JvmName("activateSubscriptionInvoiceEmailTemplateSuspend")
  public suspend fun activateSubscriptionInvoiceEmailTemplate(
    invoiceEmailTemplateId: String,
  ): ActivateSubscriptionInvoiceEmailTemplateResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("invoice-email-templates", invoiceEmailTemplateId.toString(), "activate")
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
        json.decodeFromString<ActivateSubscriptionInvoiceEmailTemplateError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionInvoiceEmailSenderDomainNotVerifiedError -> throw SubscriptionInvoiceEmailSenderDomainNotVerifiedException(httpBodyDecoded)
        is SubscriptionInvoiceEmailTemplateNotFoundError -> throw SubscriptionInvoiceEmailTemplateNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<ActivateSubscriptionInvoiceEmailTemplateResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("activateSubscriptionInvoiceEmailTemplate")
  public fun activateSubscriptionInvoiceEmailTemplateFuture(
    invoiceEmailTemplateId: String,
  ): CompletableFuture<ActivateSubscriptionInvoiceEmailTemplateResponse> = GlobalScope.future { activateSubscriptionInvoiceEmailTemplate(invoiceEmailTemplateId) }


  /**
   * 인보이스 메일 템플릿 비활성화
   *
   * 템플릿을 비활성화합니다. 활성 템플릿이 없으면 인보이스 메일을 보내지 않습니다.
   *
   * @param invoiceEmailTemplateId
   * 인보이스 메일 템플릿 아이디
   *
   * @throws DeactivateSubscriptionInvoiceEmailTemplateException
   */
  @JvmName("deactivateSubscriptionInvoiceEmailTemplateSuspend")
  public suspend fun deactivateSubscriptionInvoiceEmailTemplate(
    invoiceEmailTemplateId: String,
  ): DeactivateSubscriptionInvoiceEmailTemplateResponse {
    val httpResponse = client.post(apiBase) {
      url {
        this.appendApiPathSegments("invoice-email-templates", invoiceEmailTemplateId.toString(), "deactivate")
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
        json.decodeFromString<DeactivateSubscriptionInvoiceEmailTemplateError.Recognized>(httpBody)
      }
      catch (_: Exception) {
        throw UnknownException("Unknown API error (HTTP ${httpResponse.status.value})")
      }
      when (httpBodyDecoded) {
        is ForbiddenError -> throw ForbiddenException(httpBodyDecoded)
        is InvalidRequestError -> throw InvalidRequestException(httpBodyDecoded)
        is SubscriptionInvoiceEmailTemplateNotFoundError -> throw SubscriptionInvoiceEmailTemplateNotFoundException(httpBodyDecoded)
        is UnauthorizedError -> throw UnauthorizedException(httpBodyDecoded)
      }
    }
    val httpBody = httpResponse.body<String>()
    return try {
      json.decodeFromString<DeactivateSubscriptionInvoiceEmailTemplateResponse>(httpBody)
    }
    catch (_: Exception) {
      throw UnknownException("Unknown API response (HTTP ${httpResponse.status.value})")
    }
  }

  /** @suppress */
  @JvmName("deactivateSubscriptionInvoiceEmailTemplate")
  public fun deactivateSubscriptionInvoiceEmailTemplateFuture(
    invoiceEmailTemplateId: String,
  ): CompletableFuture<DeactivateSubscriptionInvoiceEmailTemplateResponse> = GlobalScope.future { deactivateSubscriptionInvoiceEmailTemplate(invoiceEmailTemplateId) }

  override fun close() {
    client.close()
  }
}

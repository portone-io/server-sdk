package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonClassDiscriminator
import kotlinx.serialization.json.JsonContentPolymorphicSerializer
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

@Serializable(UpdateSubscriptionInvoiceEmailTemplateErrorSerializer::class)
internal sealed interface UpdateSubscriptionInvoiceEmailTemplateError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : UpdateSubscriptionInvoiceEmailTemplateError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : UpdateSubscriptionInvoiceEmailTemplateError
}


internal object UpdateSubscriptionInvoiceEmailTemplateErrorSerializer : JsonContentPolymorphicSerializer<UpdateSubscriptionInvoiceEmailTemplateError>(UpdateSubscriptionInvoiceEmailTemplateError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out UpdateSubscriptionInvoiceEmailTemplateError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "SUBSCRIPTION_INVOICE_EMAIL_SENDER_DOMAIN_NOT_VERIFIED" -> SubscriptionInvoiceEmailSenderDomainNotVerifiedError.serializer()
      "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NAME_ALREADY_EXISTS" -> SubscriptionInvoiceEmailTemplateNameAlreadyExistsError.serializer()
      "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NOT_FOUND" -> SubscriptionInvoiceEmailTemplateNotFoundError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> UpdateSubscriptionInvoiceEmailTemplateError.Unrecognized.serializer()
    }
}

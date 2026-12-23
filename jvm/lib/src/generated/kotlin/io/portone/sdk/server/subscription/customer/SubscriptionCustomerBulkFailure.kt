package io.portone.sdk.server.subscription.customer

import kotlin.String
import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonClassDiscriminator
import kotlinx.serialization.json.JsonContentPolymorphicSerializer
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

/** 구독 고객 일괄 처리에서 한 건을 처리하지 못한 사유 */
@Serializable(SubscriptionCustomerBulkFailureSerializer::class)
public sealed interface SubscriptionCustomerBulkFailure {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : SubscriptionCustomerBulkFailure {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : SubscriptionCustomerBulkFailure
}


public object SubscriptionCustomerBulkFailureSerializer : JsonContentPolymorphicSerializer<SubscriptionCustomerBulkFailure>(SubscriptionCustomerBulkFailure::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out SubscriptionCustomerBulkFailure> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "INTERNAL" -> SubscriptionCustomerBulkFailureInternal.serializer()
      "SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES" -> SubscriptionCustomerBulkFailureBillingKeyHasSchedules.serializer()
      "SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED" -> SubscriptionCustomerBulkFailureBillingKeyRevokeFailed.serializer()
      "SUBSCRIPTION_CUSTOMER_HAS_INVOICES" -> SubscriptionCustomerBulkFailureCustomerHasInvoices.serializer()
      "SUBSCRIPTION_CUSTOMER_NOT_FOUND" -> SubscriptionCustomerBulkFailureCustomerNotFound.serializer()
      else -> SubscriptionCustomerBulkFailure.Unrecognized.serializer()
    }
}

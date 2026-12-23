package io.portone.sdk.server.subscription.invoice

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 인보이스 조회 기준 시점 */
@Serializable(SubscriptionInvoiceTimestampTypeSerializer::class)
public sealed interface SubscriptionInvoiceTimestampType {
  public val value: String
  /** 청구 일시 */
  @Serializable(BillingAtSerializer::class)
  public data object BillingAt : SubscriptionInvoiceTimestampType {
    override val value: String = "BILLING_AT"
  }
  public object BillingAtSerializer : KSerializer<BillingAt> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(BillingAt::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): BillingAt = decoder.decodeString().let {
      if (it != "BILLING_AT") {
        throw SerializationException("Expected BILLING_AT")
      } else {
        return BillingAt
      }
    }
    override fun serialize(encoder: Encoder, value: BillingAt): Unit = encoder.encodeString(value.value)
  }
  /** 생성 일시 */
  @Serializable(CreatedAtSerializer::class)
  public data object CreatedAt : SubscriptionInvoiceTimestampType {
    override val value: String = "CREATED_AT"
  }
  public object CreatedAtSerializer : KSerializer<CreatedAt> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(CreatedAt::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): CreatedAt = decoder.decodeString().let {
      if (it != "CREATED_AT") {
        throw SerializationException("Expected CREATED_AT")
      } else {
        return CreatedAt
      }
    }
    override fun serialize(encoder: Encoder, value: CreatedAt): Unit = encoder.encodeString(value.value)
  }
  /** 결제 일시 */
  @Serializable(PaidAtSerializer::class)
  public data object PaidAt : SubscriptionInvoiceTimestampType {
    override val value: String = "PAID_AT"
  }
  public object PaidAtSerializer : KSerializer<PaidAt> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(PaidAt::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): PaidAt = decoder.decodeString().let {
      if (it != "PAID_AT") {
        throw SerializationException("Expected PAID_AT")
      } else {
        return PaidAt
      }
    }
    override fun serialize(encoder: Encoder, value: PaidAt): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoiceTimestampType
}


public object SubscriptionInvoiceTimestampTypeSerializer : KSerializer<SubscriptionInvoiceTimestampType> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoiceTimestampType::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoiceTimestampType {
    val value = decoder.decodeString()
    return when (value) {
      "BILLING_AT" -> SubscriptionInvoiceTimestampType.BillingAt
      "CREATED_AT" -> SubscriptionInvoiceTimestampType.CreatedAt
      "PAID_AT" -> SubscriptionInvoiceTimestampType.PaidAt
      else -> SubscriptionInvoiceTimestampType.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoiceTimestampType): Unit = encoder.encodeString(value.value)
}

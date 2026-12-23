package io.portone.sdk.server.subscription.invoice

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 인보이스 정렬 기준 */
@Serializable(SubscriptionInvoiceSortBySerializer::class)
public sealed interface SubscriptionInvoiceSortBy {
  public val value: String
  /** 청구 일시 */
  @Serializable(BillingAtSerializer::class)
  public data object BillingAt : SubscriptionInvoiceSortBy {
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
  public data object CreatedAt : SubscriptionInvoiceSortBy {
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
  public data object PaidAt : SubscriptionInvoiceSortBy {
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
  /** 청구 총액 */
  @Serializable(TotalAmountSerializer::class)
  public data object TotalAmount : SubscriptionInvoiceSortBy {
    override val value: String = "TOTAL_AMOUNT"
  }
  public object TotalAmountSerializer : KSerializer<TotalAmount> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(TotalAmount::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): TotalAmount = decoder.decodeString().let {
      if (it != "TOTAL_AMOUNT") {
        throw SerializationException("Expected TOTAL_AMOUNT")
      } else {
        return TotalAmount
      }
    }
    override fun serialize(encoder: Encoder, value: TotalAmount): Unit = encoder.encodeString(value.value)
  }
  /**
   * 마지막 결제 시도 일시
   *
   * 결제를 시도한 적 없는 인보이스는 뒤로 갑니다.
   */
  @Serializable(LastAttemptedAtSerializer::class)
  public data object LastAttemptedAt : SubscriptionInvoiceSortBy {
    override val value: String = "LAST_ATTEMPTED_AT"
  }
  public object LastAttemptedAtSerializer : KSerializer<LastAttemptedAt> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(LastAttemptedAt::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): LastAttemptedAt = decoder.decodeString().let {
      if (it != "LAST_ATTEMPTED_AT") {
        throw SerializationException("Expected LAST_ATTEMPTED_AT")
      } else {
        return LastAttemptedAt
      }
    }
    override fun serialize(encoder: Encoder, value: LastAttemptedAt): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoiceSortBy
}


public object SubscriptionInvoiceSortBySerializer : KSerializer<SubscriptionInvoiceSortBy> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoiceSortBy::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoiceSortBy {
    val value = decoder.decodeString()
    return when (value) {
      "BILLING_AT" -> SubscriptionInvoiceSortBy.BillingAt
      "CREATED_AT" -> SubscriptionInvoiceSortBy.CreatedAt
      "PAID_AT" -> SubscriptionInvoiceSortBy.PaidAt
      "TOTAL_AMOUNT" -> SubscriptionInvoiceSortBy.TotalAmount
      "LAST_ATTEMPTED_AT" -> SubscriptionInvoiceSortBy.LastAttemptedAt
      else -> SubscriptionInvoiceSortBy.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoiceSortBy): Unit = encoder.encodeString(value.value)
}

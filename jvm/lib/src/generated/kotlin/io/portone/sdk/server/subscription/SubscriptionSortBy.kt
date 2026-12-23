package io.portone.sdk.server.subscription

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 정렬 기준 */
@Serializable(SubscriptionSortBySerializer::class)
public sealed interface SubscriptionSortBy {
  public val value: String
  /** 생성 일시 */
  @Serializable(CreatedAtSerializer::class)
  public data object CreatedAt : SubscriptionSortBy {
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
  /** 결제 시작일 */
  @Serializable(BillStartDateSerializer::class)
  public data object BillStartDate : SubscriptionSortBy {
    override val value: String = "BILL_START_DATE"
  }
  public object BillStartDateSerializer : KSerializer<BillStartDate> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(BillStartDate::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): BillStartDate = decoder.decodeString().let {
      if (it != "BILL_START_DATE") {
        throw SerializationException("Expected BILL_START_DATE")
      } else {
        return BillStartDate
      }
    }
    override fun serialize(encoder: Encoder, value: BillStartDate): Unit = encoder.encodeString(value.value)
  }
  /** 다음 청구 일시 */
  @Serializable(NextBillingAtSerializer::class)
  public data object NextBillingAt : SubscriptionSortBy {
    override val value: String = "NEXT_BILLING_AT"
  }
  public object NextBillingAtSerializer : KSerializer<NextBillingAt> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(NextBillingAt::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): NextBillingAt = decoder.decodeString().let {
      if (it != "NEXT_BILLING_AT") {
        throw SerializationException("Expected NEXT_BILLING_AT")
      } else {
        return NextBillingAt
      }
    }
    override fun serialize(encoder: Encoder, value: NextBillingAt): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionSortBy
}


public object SubscriptionSortBySerializer : KSerializer<SubscriptionSortBy> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionSortBy::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionSortBy {
    val value = decoder.decodeString()
    return when (value) {
      "CREATED_AT" -> SubscriptionSortBy.CreatedAt
      "BILL_START_DATE" -> SubscriptionSortBy.BillStartDate
      "NEXT_BILLING_AT" -> SubscriptionSortBy.NextBillingAt
      else -> SubscriptionSortBy.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionSortBy): Unit = encoder.encodeString(value.value)
}

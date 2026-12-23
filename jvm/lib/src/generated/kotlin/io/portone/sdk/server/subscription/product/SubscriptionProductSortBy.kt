package io.portone.sdk.server.subscription.product

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 상품 정렬 기준 */
@Serializable(SubscriptionProductSortBySerializer::class)
public sealed interface SubscriptionProductSortBy {
  public val value: String
  /** 생성 일시 */
  @Serializable(CreatedAtSerializer::class)
  public data object CreatedAt : SubscriptionProductSortBy {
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
  /**
   * 상품 가격
   *
   * 통화를 구분하지 않고 금액의 숫자로 비교합니다.
   */
  @Serializable(AmountSerializer::class)
  public data object Amount : SubscriptionProductSortBy {
    override val value: String = "AMOUNT"
  }
  public object AmountSerializer : KSerializer<Amount> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Amount::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Amount = decoder.decodeString().let {
      if (it != "AMOUNT") {
        throw SerializationException("Expected AMOUNT")
      } else {
        return Amount
      }
    }
    override fun serialize(encoder: Encoder, value: Amount): Unit = encoder.encodeString(value.value)
  }
  /** 활성 구독 수 */
  @Serializable(ActiveSubscriptionCountSerializer::class)
  public data object ActiveSubscriptionCount : SubscriptionProductSortBy {
    override val value: String = "ACTIVE_SUBSCRIPTION_COUNT"
  }
  public object ActiveSubscriptionCountSerializer : KSerializer<ActiveSubscriptionCount> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(ActiveSubscriptionCount::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): ActiveSubscriptionCount = decoder.decodeString().let {
      if (it != "ACTIVE_SUBSCRIPTION_COUNT") {
        throw SerializationException("Expected ACTIVE_SUBSCRIPTION_COUNT")
      } else {
        return ActiveSubscriptionCount
      }
    }
    override fun serialize(encoder: Encoder, value: ActiveSubscriptionCount): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionProductSortBy
}


public object SubscriptionProductSortBySerializer : KSerializer<SubscriptionProductSortBy> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionProductSortBy::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionProductSortBy {
    val value = decoder.decodeString()
    return when (value) {
      "CREATED_AT" -> SubscriptionProductSortBy.CreatedAt
      "AMOUNT" -> SubscriptionProductSortBy.Amount
      "ACTIVE_SUBSCRIPTION_COUNT" -> SubscriptionProductSortBy.ActiveSubscriptionCount
      else -> SubscriptionProductSortBy.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionProductSortBy): Unit = encoder.encodeString(value.value)
}

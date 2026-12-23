package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 상품 과세 구분 */
@Serializable(SubscriptionProductTaxTypeSerializer::class)
public sealed interface SubscriptionProductTaxType {
  public val value: String
  /**
   * 과세
   *
   * 부가세를 포함해 청구합니다.
   */
  @Serializable(TaxableSerializer::class)
  public data object Taxable : SubscriptionProductTaxType {
    override val value: String = "TAXABLE"
  }
  public object TaxableSerializer : KSerializer<Taxable> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Taxable::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Taxable = decoder.decodeString().let {
      if (it != "TAXABLE") {
        throw SerializationException("Expected TAXABLE")
      } else {
        return Taxable
      }
    }
    override fun serialize(encoder: Encoder, value: Taxable): Unit = encoder.encodeString(value.value)
  }
  /**
   * 면세
   *
   * 이 상품의 금액은 부가세 없이 면세 금액으로 청구합니다.
   */
  @Serializable(TaxFreeSerializer::class)
  public data object TaxFree : SubscriptionProductTaxType {
    override val value: String = "TAX_FREE"
  }
  public object TaxFreeSerializer : KSerializer<TaxFree> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(TaxFree::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): TaxFree = decoder.decodeString().let {
      if (it != "TAX_FREE") {
        throw SerializationException("Expected TAX_FREE")
      } else {
        return TaxFree
      }
    }
    override fun serialize(encoder: Encoder, value: TaxFree): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionProductTaxType
}


public object SubscriptionProductTaxTypeSerializer : KSerializer<SubscriptionProductTaxType> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionProductTaxType::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionProductTaxType {
    val value = decoder.decodeString()
    return when (value) {
      "TAXABLE" -> SubscriptionProductTaxType.Taxable
      "TAX_FREE" -> SubscriptionProductTaxType.TaxFree
      else -> SubscriptionProductTaxType.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionProductTaxType): Unit = encoder.encodeString(value.value)
}

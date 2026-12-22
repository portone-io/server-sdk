package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/**
 * 구독 인보이스 결제 실패 사유 분류
 *
 * 결제사 실패 메시지를 단어로 묶은 것입니다.
 */
@Serializable(SubscriptionInvoicePaymentFailureReasonSerializer::class)
public sealed interface SubscriptionInvoicePaymentFailureReason {
  public val value: String
  /**
   * 잔액 부족·한도 초과
   *
   * 결제사마다 둘을 구분하지 않는 곳이 있어 하나로 묶습니다.
   */
  @Serializable(InsufficientFundsOrLimitExceededSerializer::class)
  public data object InsufficientFundsOrLimitExceeded : SubscriptionInvoicePaymentFailureReason {
    override val value: String = "INSUFFICIENT_FUNDS_OR_LIMIT_EXCEEDED"
  }
  public object InsufficientFundsOrLimitExceededSerializer : KSerializer<InsufficientFundsOrLimitExceeded> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(InsufficientFundsOrLimitExceeded::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): InsufficientFundsOrLimitExceeded = decoder.decodeString().let {
      if (it != "INSUFFICIENT_FUNDS_OR_LIMIT_EXCEEDED") {
        throw SerializationException("Expected INSUFFICIENT_FUNDS_OR_LIMIT_EXCEEDED")
      } else {
        return InsufficientFundsOrLimitExceeded
      }
    }
    override fun serialize(encoder: Encoder, value: InsufficientFundsOrLimitExceeded): Unit = encoder.encodeString(value.value)
  }
  /**
   * 이용 불가 카드
   *
   * 정지·도난·분실·해지·연체·미등록 등 그 카드로는 결제할 수 없는 상태입니다.
   */
  @Serializable(CardUnavailableSerializer::class)
  public data object CardUnavailable : SubscriptionInvoicePaymentFailureReason {
    override val value: String = "CARD_UNAVAILABLE"
  }
  public object CardUnavailableSerializer : KSerializer<CardUnavailable> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(CardUnavailable::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): CardUnavailable = decoder.decodeString().let {
      if (it != "CARD_UNAVAILABLE") {
        throw SerializationException("Expected CARD_UNAVAILABLE")
      } else {
        return CardUnavailable
      }
    }
    override fun serialize(encoder: Encoder, value: CardUnavailable): Unit = encoder.encodeString(value.value)
  }
  /** 카드 유효기간 오류 */
  @Serializable(CardExpiredSerializer::class)
  public data object CardExpired : SubscriptionInvoicePaymentFailureReason {
    override val value: String = "CARD_EXPIRED"
  }
  public object CardExpiredSerializer : KSerializer<CardExpired> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(CardExpired::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): CardExpired = decoder.decodeString().let {
      if (it != "CARD_EXPIRED") {
        throw SerializationException("Expected CARD_EXPIRED")
      } else {
        return CardExpired
      }
    }
    override fun serialize(encoder: Encoder, value: CardExpired): Unit = encoder.encodeString(value.value)
  }
  /**
   * 카드사 거절
   *
   * 카드사 거절, 카드사 문의 요망, 사기 거래 의심입니다.
   */
  @Serializable(DeclinedSerializer::class)
  public data object Declined : SubscriptionInvoicePaymentFailureReason {
    override val value: String = "DECLINED"
  }
  public object DeclinedSerializer : KSerializer<Declined> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Declined::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Declined = decoder.decodeString().let {
      if (it != "DECLINED") {
        throw SerializationException("Expected DECLINED")
      } else {
        return Declined
      }
    }
    override fun serialize(encoder: Encoder, value: Declined): Unit = encoder.encodeString(value.value)
  }
  /**
   * 기타
   *
   * 카드 정보 오류, 가맹점 설정, 은행 점검, 최소 금액 미달 등 위에 들지 않는 실패입니다.
   */
  @Serializable(OtherSerializer::class)
  public data object Other : SubscriptionInvoicePaymentFailureReason {
    override val value: String = "OTHER"
  }
  public object OtherSerializer : KSerializer<Other> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Other::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Other = decoder.decodeString().let {
      if (it != "OTHER") {
        throw SerializationException("Expected OTHER")
      } else {
        return Other
      }
    }
    override fun serialize(encoder: Encoder, value: Other): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoicePaymentFailureReason
}


public object SubscriptionInvoicePaymentFailureReasonSerializer : KSerializer<SubscriptionInvoicePaymentFailureReason> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoicePaymentFailureReason::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoicePaymentFailureReason {
    val value = decoder.decodeString()
    return when (value) {
      "INSUFFICIENT_FUNDS_OR_LIMIT_EXCEEDED" -> SubscriptionInvoicePaymentFailureReason.InsufficientFundsOrLimitExceeded
      "CARD_UNAVAILABLE" -> SubscriptionInvoicePaymentFailureReason.CardUnavailable
      "CARD_EXPIRED" -> SubscriptionInvoicePaymentFailureReason.CardExpired
      "DECLINED" -> SubscriptionInvoicePaymentFailureReason.Declined
      "OTHER" -> SubscriptionInvoicePaymentFailureReason.Other
      else -> SubscriptionInvoicePaymentFailureReason.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoicePaymentFailureReason): Unit = encoder.encodeString(value.value)
}

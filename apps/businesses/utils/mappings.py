from apps.businesses.forms import (
    BusinessBankPaymentMethodForm,
    BusinessBankTransferPaymentMethodForm,
    BusinessEmailPaymentMethodForm,
    BusinessMobilePaymentMethodForm,
    BusinessURLPaymentMethodForm,
)
from apps.businesses.models import (
    BusinessBankPaymentMethod,
    BusinessBankTransferPaymentMethod,
    BusinessEmailPaymentMethod,
    BusinessMobilePaymentMethod,
    BusinessURLPaymentMethod,
    PaymentMethod,
)

PAYMENT_METHOD_TYPE_MAPPING = {
    PaymentMethod.Type.BANK: (BusinessBankPaymentMethod, BusinessBankPaymentMethodForm),
    PaymentMethod.Type.EMAIL: (BusinessEmailPaymentMethod, BusinessEmailPaymentMethodForm),
    PaymentMethod.Type.MOBILE: (BusinessMobilePaymentMethod, BusinessMobilePaymentMethodForm),
    PaymentMethod.Type.URL: (BusinessURLPaymentMethod, BusinessURLPaymentMethodForm),
    PaymentMethod.Type.BANK_TRANSFER: (
        BusinessBankTransferPaymentMethod,
        BusinessBankTransferPaymentMethodForm,
    ),
}

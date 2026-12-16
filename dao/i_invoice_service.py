
from abc import ABC, abstractmethod


class IInvoiceService(ABC):

    @abstractmethod
    def generate_invoice(self, session_id: int):
        pass

    @abstractmethod
    def pay_invoice(self, invoice_id: int):
        pass

    @abstractmethod
    def get_invoice(self, invoice_id: int):
        pass

    @abstractmethod
    def get_all_invoices(self):
        pass

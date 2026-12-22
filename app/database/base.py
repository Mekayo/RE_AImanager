from abc import ABC, abstractmethod
from RE_AImanager.app.schemas.receipt import ReceiptData

class BaseExtractor(ABC):
    @abstractmethod
    def extract(self, file_bytes: bytes, content_type:str) -> ReceiptData:
        pass 
    
class OCRExtractor(BaseExtractor):
    @abstractmethod
    def extract(self, file_bytes: bytes, content_type:str) -> ReceiptData:
        pass

class LLMExtractor(BaseExtractor):
    @abstractmethod
    def extract(self, file_bytes: bytes, content_type:str) -> ReceiptData:
        pass 

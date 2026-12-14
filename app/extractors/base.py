from abc import ABC, abstractmethod
from app.schemas import RecieptData

class BaseExtractor(ABC):
    @abstractmethod
    def extract(self, file_bytes: bytes, content_type:str) -> RecieptData:
        pass 
    
class OCRExtractor(BaseExtractor):
    @abstractmethod
    def extract(self, file_bytes: bytes, content_type:str) -> RecieptData:
        pass

class LLMExtractor(BaseExtractor):
    @abstractmethod
    def extract(self, file_bytes: bytes, content_type:str) -> RecieptData:
        pass 

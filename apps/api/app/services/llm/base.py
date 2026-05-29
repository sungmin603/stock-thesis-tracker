from abc import ABC, abstractmethod

from app.schemas.ai import ThesisDraftRequest, ThesisDraftResponse


class LLMProvider(ABC):
    @property
    @abstractmethod
    def model_name(self) -> str | None:
        raise NotImplementedError

    @abstractmethod
    async def generate_thesis_draft(self, request: ThesisDraftRequest) -> ThesisDraftResponse:
        raise NotImplementedError

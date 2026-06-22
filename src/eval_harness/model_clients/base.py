from abc import ABC, abstractmethod

from eval_harness.schemas import GoldenExample


class ModelClient(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def generate(self, example: GoldenExample) -> str:
        raise NotImplementedError


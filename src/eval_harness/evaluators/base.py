from abc import ABC, abstractmethod

from eval_harness.schemas import DeterministicScore, GoldenExample


class Evaluator(ABC):
    @abstractmethod
    def score(self, example: GoldenExample, output: str, model_name: str) -> DeterministicScore:
        raise NotImplementedError


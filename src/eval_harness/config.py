from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class AppConfig:
    project_root: Path
    data_dir: Path
    golden_dir: Path
    sample_runs_dir: Path


def get_project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def get_config(project_root: Path | None = None) -> AppConfig:
    root = project_root or get_project_root()
    data_dir = root / "data"
    return AppConfig(
        project_root=root,
        data_dir=data_dir,
        golden_dir=data_dir / "golden",
        sample_runs_dir=data_dir / "sample_runs",
    )


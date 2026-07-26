from pathlib import Path

ROOT = Path(__file__).parents[1]


def test_every_procedure_is_labelled_synthetic() -> None:
    procedures = list((ROOT / "data" / "synthetic-procedures").glob("*.md"))
    assert procedures
    for procedure in procedures:
        text = procedure.read_text(encoding="utf-8").lower()
        assert "synthetic public demonstration" in text
        assert "revision:" in text


def test_no_secret_file_is_committed() -> None:
    assert not (ROOT / ".env").exists()


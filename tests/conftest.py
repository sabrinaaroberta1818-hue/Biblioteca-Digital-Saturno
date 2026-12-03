
import importlib.util
from pathlib import Path

import pytest

# Localiza o app.py na raiz do projeto
CAMINHO_APP = Path(__file__).resolve().parents[1] / "app.py"

spec = importlib.util.spec_from_file_location("saturno_app", CAMINHO_APP)
modulo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(modulo)


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    """Cria banco e pasta de uploads temporários para cada teste."""
    banco_teste = tmp_path / "biblioteca_teste.db"
    uploads_teste = tmp_path / "uploads"
    uploads_teste.mkdir()

    monkeypatch.setattr(modulo, "DB", str(banco_teste))
    monkeypatch.setattr(modulo, "UPLOAD_FOLDER", str(uploads_teste))

    modulo.iniciar_banco()
    modulo.app.config.update(TESTING=True)

    with modulo.app.test_client() as cliente:
        yield cliente


@pytest.fixture
def app_module():
    return modulo
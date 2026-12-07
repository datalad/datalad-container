"""Tests of the docker adapter that do not need docker."""

import io
import tarfile
import warnings

import pytest

import datalad_container.adapters.docker as da


def _tar_with(tmp_path, names):
    path = tmp_path / "image.tar"
    with tarfile.open(path, mode="w") as tar:
        for name in names:
            data = b"{}"
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    return path


def test_safe_extract_no_warning(tmp_path, monkeypatch):
    # Debian's and Ubuntu's Python default to the "data" filter, which
    # would hide the warning other builds give without a filter
    monkeypatch.setattr(tarfile.TarFile, "extraction_filter", None,
                        raising=False)
    out = tmp_path / "out"
    out.mkdir()
    with tarfile.open(_tar_with(tmp_path, ["manifest.json", "a/b.json"])) \
            as tar, warnings.catch_warnings():
        warnings.simplefilter("error")
        da._safe_extract(tar, path=str(out))
    assert (out / "manifest.json").exists()
    assert (out / "a" / "b.json").exists()


def test_safe_extract_refuses_traversal(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    with tarfile.open(_tar_with(tmp_path, ["../escaped.json"])) as tar:
        with pytest.raises(Exception, match="Path Traversal"):
            da._safe_extract(tar, path=str(out))
    assert not (tmp_path / "escaped.json").exists()

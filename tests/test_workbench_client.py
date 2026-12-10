# Copyright (C) 2023 - 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: MIT
#
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Unit tests for ``WorkbenchClient``."""

import builtins
import logging
import os
from unittest.mock import MagicMock

import pytest

from ansys.api.workbench.v0 import workbench_pb2 as wb
from ansys.workbench.core import workbench_client as wc
from ansys.workbench.core.workbench_client import WorkbenchClient

CHUNK = 65536


def _last_request(grpc):
    return grpc.stub.RunScript.call_args.args[0]


def _capture_uploads(stub, response=None):
    """Make ``stub.UploadFile`` drain its request iterator and record the requests per call."""
    uploads = []

    def upload(requests):
        uploads.append(list(requests))
        return response if response is not None else wb.UploadFileResponse(file_name="f")

    stub.UploadFile.side_effect = upload
    return uploads


def _download_responses(*chunks, file_size=None, is_archive=False):
    if file_size is None:
        file_size = sum(len(c) for c in chunks)
    info = wb.DownloadFileResponse(
        file_info=wb.DownloadFileInfo(is_archive=is_archive, file_size=file_size)
    )
    return [info] + [wb.DownloadFileResponse(file_content=c) for c in chunks]


# --------------------------------------------------------------------------- connection


class TestConnection:
    """Construction, connection, and disconnection."""

    def test_init_stores_settings_without_connecting(self, grpc, tmp_path):
        """The constructor stores settings and does not open a channel."""
        c = WorkbenchClient(str(tmp_path), "myhost", 1234, "mtls")
        assert c.workdir == str(tmp_path)
        assert (c._server_host, c._server_port, c._server_security) == ("myhost", 1234, "mtls")
        grpc.create_channel.assert_not_called()

    def test_init_attaches_console_handler_to_wb_logger(self, grpc, tmp_path):
        """The ``WB`` logger gets a WARNING-level console handler and does not propagate."""
        c = WorkbenchClient(str(tmp_path), "h", 1, "insecure")
        logger = logging.getLogger("WB")
        handler = c._WorkbenchClient__log_console_handler
        assert handler in logger.handlers
        assert handler.level == logging.WARNING
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_connect_creates_channel_and_stub(self, grpc, tmp_path):
        """``_connect`` passes the server settings to ``create_channel``."""
        c = WorkbenchClient(str(tmp_path), "myhost", 1234, "wnua")
        c._connect()
        grpc.create_channel.assert_called_once_with(
            host="myhost", port=1234, transport_mode="wnua", certs_dir=None, grpc_options=None
        )
        grpc.stub_cls.assert_called_once_with(grpc.channel)
        assert c.stub is grpc.stub
        assert c._is_connected()

    def test_disconnect_closes_channel_and_resets_state(self, client, grpc):
        """``_disconnect`` closes the channel and forgets the cached server version."""
        client._server_version = 271
        client._disconnect()
        grpc.channel.close.assert_called_once()
        assert client.channel is None
        assert client.stub is None
        assert client._server_version == -1
        assert not client._is_connected()

    def test_disconnect_twice_closes_once(self, client, grpc):
        """A second ``_disconnect`` is a no-op."""
        client._disconnect()
        client._disconnect()
        grpc.channel.close.assert_called_once()

    def test_context_manager_connects_and_disconnects(self, grpc, tmp_path):
        """Entering connects; exiting disconnects."""
        c = WorkbenchClient(str(tmp_path), "h", 1, "insecure")
        with c as entered:
            assert entered is c
            assert c._is_connected()
        grpc.channel.close.assert_called_once()
        assert not c._is_connected()

    def test_context_manager_disconnects_on_exception(self, grpc, tmp_path):
        """The channel is closed even when the body raises."""
        c = WorkbenchClient(str(tmp_path), "h", 1, "insecure")
        with pytest.raises(RuntimeError):
            with c:
                raise RuntimeError("boom")
        grpc.channel.close.assert_called_once()

    def test_run_script_before_ever_connecting_returns_none(self, grpc, tmp_path):
        """A never-connected client reports 'not connected' instead of crashing."""
        c = WorkbenchClient(str(tmp_path), "h", 1, "insecure")
        assert c.run_script_string("x") is None


# --------------------------------------------------------------------------- server_version


class TestServerVersion:
    """The ``server_version`` property."""

    def test_queries_server_and_converts_to_int(self, client, grpc, script_response):
        """``"27.2"`` from the server becomes ``272``."""
        grpc.stub.RunScript.return_value = [script_response(result="27.2")]
        assert client.server_version == 272
        assert "GetFrameworkVersion()" in _last_request(grpc).content

    def test_is_cached(self, client, grpc, script_response):
        """The server is queried only once."""
        grpc.stub.RunScript.return_value = [script_response(result="26.1")]
        assert client.server_version == 261
        assert client.server_version == 261
        assert grpc.stub.RunScript.call_count == 1

    def test_cache_is_cleared_by_disconnect(self, client, grpc, script_response):
        """A reconnect queries the version again."""
        grpc.stub.RunScript.return_value = [script_response(result="25.2")]
        assert client.server_version == 252
        client._disconnect()
        client._connect()
        grpc.stub.RunScript.return_value = [script_response(result="26.1")]
        assert client.server_version == 261
        assert grpc.stub.RunScript.call_count == 2


# --------------------------------------------------------------------------- run_script_string


class TestRunScriptString:
    """Running scripts given as strings."""

    def test_returns_json_decoded_result(self, client, grpc, script_response):
        """The server's JSON result is decoded."""
        grpc.stub.RunScript.return_value = [script_response(result={"a": [1, 2]})]
        assert client.run_script_string("print(1)") == {"a": [1, 2]}
        assert _last_request(grpc).content == "print(1)"

    def test_returns_none_when_not_connected(self, client, grpc, caplog):
        """No RPC is made after disconnecting."""
        client._disconnect()
        assert client.run_script_string("x") is None
        grpc.stub.RunScript.assert_not_called()
        assert "not yet connected" in caplog.text

    def test_returns_none_and_logs_on_script_error(self, client, grpc, script_response, caplog):
        """A server-side script error is logged and ``None`` returned."""
        grpc.stub.RunScript.return_value = [script_response(error="NameError: foo")]
        assert client.run_script_string("foo") is None
        assert "NameError: foo" in caplog.text

    def test_returns_none_when_stream_has_no_result(self, client, grpc):
        """An empty response stream yields ``None``."""
        grpc.stub.RunScript.return_value = []
        assert client.run_script_string("x") is None

    def test_reads_result_after_log_only_responses(
        self, client, grpc, script_response, wb_log_records
    ):
        """Log-only responses are consumed before the final result."""
        grpc.stub.RunScript.return_value = [
            script_response(logs=[(wb.LOG_INFO, "step 1")]),
            script_response(logs=[(wb.LOG_INFO, "step 2")]),
            script_response(result=42),
        ]
        assert client.run_script_string("x") == 42
        assert [r.getMessage() for r in wb_log_records] == ["step 1", "step 2"]

    @pytest.mark.parametrize(
        "server_level, python_level",
        [
            (wb.LOG_DEBUG, logging.DEBUG),
            (wb.LOG_INFO, logging.INFO),
            (wb.LOG_WARNING, logging.WARNING),
            (wb.LOG_ERROR, logging.ERROR),
            (wb.LOG_FATAL, logging.CRITICAL),
        ],
    )
    def test_forwards_server_logs_at_matching_level(
        self, client, grpc, script_response, wb_log_records, server_level, python_level
    ):
        """Server log entries are re-emitted on the ``WB`` logger at the mapped level."""
        grpc.stub.RunScript.return_value = [
            script_response(result=1, logs=[(server_level, "server says")])
        ]
        client.run_script_string("x")
        assert [(r.levelno, r.getMessage()) for r in wb_log_records] == [
            (python_level, "server says")
        ]

    def test_ignores_server_logs_with_level_none(
        self, client, grpc, script_response, wb_log_records
    ):
        """``LOG_NONE`` entries are dropped."""
        grpc.stub.RunScript.return_value = [script_response(result=1, logs=[(wb.LOG_NONE, "x")])]
        client.run_script_string("x")
        assert wb_log_records == []

    @pytest.mark.parametrize(
        "log_level, expected",
        [
            ("debug", wb.LOG_DEBUG),
            ("DEBUG", wb.LOG_DEBUG),
            ("info", wb.LOG_INFO),
            ("warning", wb.LOG_WARNING),
            ("error", wb.LOG_ERROR),
            ("critical", wb.LOG_FATAL),
            ("fatal", wb.LOG_FATAL),
            ("none", wb.LOG_NONE),
            ("not-a-level", wb.LOG_NONE),
        ],
    )
    def test_sends_requested_log_level(self, client, grpc, script_response, log_level, expected):
        """The ``log_level`` argument is translated to the server enum."""
        grpc.stub.RunScript.return_value = [script_response(result=1)]
        client.run_script_string("x", log_level=log_level)
        assert _last_request(grpc).log_level == expected

    def test_default_log_level_is_error(self, client, grpc, script_response):
        """Without ``log_level`` the server is asked for errors only."""
        grpc.stub.RunScript.return_value = [script_response(result=1)]
        client.run_script_string("x")
        assert _last_request(grpc).log_level == wb.LOG_ERROR

    @pytest.mark.parametrize(
        "script, args, expected",
        [
            ("a=$$x%%1%%", {"x": 10}, "a=10"),
            ("a=$$x%%1%%", None, "a=1"),
            ("a=$$x%%1%%", {}, "a=1"),
            ("a=$$x%%1%%; b=$$y%%2%%", {"y": "'s'"}, "a=1; b='s'"),
            ("a=$$x%%1%%; b=$$x%%2%%", {"x": 7}, "a=7; b=7"),
            ("a=$$x%%%%", None, "a="),
            ("a=$$x%%hello world%%", None, "a=hello world"),
            ("a=$$x%%1%%", {"x": [1, 2]}, "a=[1, 2]"),
            ("no placeholders", {"x": 1}, "no placeholders"),
        ],
    )
    def test_substitutes_script_arguments(
        self, client, grpc, script_response, script, args, expected
    ):
        """``$$name%%default%%`` is replaced by the argument value or its default."""
        grpc.stub.RunScript.return_value = [script_response(result=1)]
        client.run_script_string(script, args=args)
        assert _last_request(grpc).content == expected

    @pytest.mark.parametrize("value", [r"C:\temp\Users", r"\1\g<0>", "$$other%%d%%"])
    def test_substitutes_argument_values_literally(self, client, grpc, script_response, value):
        """Backslashes, group references, and placeholder text in values are not interpreted."""
        grpc.stub.RunScript.return_value = [script_response(result=1)]
        client.run_script_string("p=r'$$path%%%%'", args={"path": value, "other": "X"})
        assert _last_request(grpc).content == f"p=r'{value}'"

    @pytest.mark.parametrize("bad_name", ["a-b", "a b", "a.b", "", "x;import os"])
    def test_rejects_illegal_argument_names(self, client, grpc, caplog, bad_name):
        """Argument names must be word characters only; nothing is sent otherwise."""
        assert client.run_script_string("x", args={bad_name: 1}) is None
        grpc.stub.RunScript.assert_not_called()
        assert "illegal character" in caplog.text


# --------------------------------------------------------------------------- run_script_file


class TestRunScriptFile:
    """Running scripts from files in the client working directory."""

    def test_reads_file_from_workdir_and_strips_bom(self, client, grpc, script_response, tmp_path):
        """The file is read as UTF-8 with an optional BOM; args and log level are forwarded."""
        (tmp_path / "s.py").write_text("v=$$v%%0%%\n# é", encoding="utf-8-sig")
        grpc.stub.RunScript.return_value = [script_response(result="ok")]
        assert client.run_script_file("s.py", args={"v": 7}, log_level="info") == "ok"
        request = _last_request(grpc)
        assert request.content == "v=7\n# é"
        assert request.log_level == wb.LOG_INFO

    def test_returns_none_when_not_connected(self, client, grpc, tmp_path):
        """No file access or RPC happens when disconnected."""
        client._disconnect()
        assert client.run_script_file("missing.py") is None
        grpc.stub.RunScript.assert_not_called()

    def test_missing_file_raises(self, client):
        """A missing script file is reported to the caller."""
        with pytest.raises(FileNotFoundError):
            client.run_script_file("missing.py")


# --------------------------------------------------------------------------- upload_file


class TestUploadFile:
    """Uploading files to the server."""

    def test_streams_file_name_then_content(self, client, grpc, tmp_path):
        """The first request carries only the name; following requests carry the bytes."""
        f = tmp_path / "data.bin"
        f.write_bytes(b"hello")
        uploads = _capture_uploads(grpc.stub)
        client.upload_file(str(f), show_progress=False)
        assert len(uploads) == 1
        first, *rest = uploads[0]
        assert first.file_name == "data.bin"
        assert first.file_content == b""
        assert b"".join(r.file_content for r in rest) == b"hello"

    def test_splits_content_into_64k_chunks(self, client, grpc, tmp_path):
        """Content is sent in 64 KiB chunks."""
        content = os.urandom(2 * CHUNK + 10)
        (tmp_path / "big.bin").write_bytes(content)
        uploads = _capture_uploads(grpc.stub)
        client.upload_file("big.bin", show_progress=False)
        chunks = [r.file_content for r in uploads[0][1:]]
        assert [len(c) for c in chunks] == [CHUNK, CHUNK, 10]
        assert b"".join(chunks) == content

    def test_empty_file_sends_only_name(self, client, grpc, tmp_path):
        """An empty file results in a single name-only request."""
        (tmp_path / "empty.txt").write_bytes(b"")
        uploads = _capture_uploads(grpc.stub)
        client.upload_file("empty.txt", show_progress=False)
        assert [r.file_name for r in uploads[0]] == ["empty.txt"]

    def test_relative_path_is_resolved_against_workdir(self, client, grpc, tmp_path):
        """Relative paths are looked up in the client working directory."""
        (tmp_path / "rel.txt").write_bytes(b"x")
        uploads = _capture_uploads(grpc.stub)
        client.upload_file("rel.txt", show_progress=False)
        assert uploads[0][0].file_name == "rel.txt"

    def test_uploads_multiple_files(self, client, grpc, tmp_path):
        """Each positional argument is uploaded."""
        for name in ("a.txt", "b.txt"):
            (tmp_path / name).write_bytes(name.encode())
        uploads = _capture_uploads(grpc.stub)
        client.upload_file("a.txt", str(tmp_path / "b.txt"), show_progress=False)
        assert [u[0].file_name for u in uploads] == ["a.txt", "b.txt"]

    @pytest.mark.parametrize("pattern", ["*.txt", "?.txt"])
    def test_relative_wildcards_expand_in_workdir(self, client, grpc, tmp_path, pattern):
        """Wildcards are expanded relative to the working directory."""
        for name in ("a.txt", "b.txt", "c.dat"):
            (tmp_path / name).write_bytes(b"x")
        uploads = _capture_uploads(grpc.stub)
        client.upload_file(pattern, show_progress=False)
        assert sorted(u[0].file_name for u in uploads) == ["a.txt", "b.txt"]

    def test_absolute_wildcard_is_expanded(self, client, grpc, tmp_path):
        """Absolute wildcard patterns are expanded as-is."""
        sub = tmp_path / "sub"
        sub.mkdir()
        (sub / "x.csv").write_bytes(b"1")
        (sub / "y.csv").write_bytes(b"2")
        uploads = _capture_uploads(grpc.stub)
        client.upload_file(str(sub / "*.csv"), show_progress=False)
        assert sorted(u[0].file_name for u in uploads) == ["x.csv", "y.csv"]

    def test_wildcard_without_matches_uploads_nothing(self, client, grpc):
        """A pattern matching nothing makes no RPC."""
        client.upload_file("*.nothing", show_progress=False)
        grpc.stub.UploadFile.assert_not_called()

    def test_skips_missing_files_with_warning(self, client, grpc, tmp_path, caplog):
        """Missing files are skipped and reported; existing ones are still uploaded."""
        (tmp_path / "here.txt").write_bytes(b"x")
        uploads = _capture_uploads(grpc.stub)
        client.upload_file("here.txt", "gone.txt", show_progress=False)
        assert [u[0].file_name for u in uploads] == ["here.txt"]
        assert "gone.txt" in caplog.text

    def test_directories_are_skipped(self, client, grpc, tmp_path):
        """Only regular files are uploaded."""
        (tmp_path / "folder").mkdir()
        client.upload_file("folder", show_progress=False)
        grpc.stub.UploadFile.assert_not_called()

    def test_logs_server_error(self, client, grpc, tmp_path, caplog):
        """An error in the upload response is logged."""
        (tmp_path / "a.txt").write_bytes(b"x")
        _capture_uploads(grpc.stub, wb.UploadFileResponse(error="disk full"))
        client.upload_file("a.txt", show_progress=False)
        assert "disk full" in caplog.text

    def test_does_nothing_when_not_connected(self, client, grpc, tmp_path):
        """No RPC is made after disconnecting."""
        (tmp_path / "a.txt").write_bytes(b"x")
        client._disconnect()
        client.upload_file("a.txt")
        grpc.stub.UploadFile.assert_not_called()

    def test_progress_bar_tracks_bytes(self, client, grpc, tmp_path, monkeypatch):
        """With ``show_progress`` a bar sized to the file is updated per chunk and closed."""
        (tmp_path / "p.bin").write_bytes(b"x" * (CHUNK + 1))
        bar = MagicMock()
        tqdm_cls = MagicMock(return_value=bar)
        monkeypatch.setattr(wc.tqdm, "tqdm", tqdm_cls)
        _capture_uploads(grpc.stub)
        client.upload_file("p.bin")
        assert tqdm_cls.call_args.kwargs["total"] == CHUNK + 1
        assert [c.args[0] for c in bar.update.call_args_list] == [CHUNK, 1]
        bar.close.assert_called_once()

    def test_no_progress_bar_when_disabled(self, client, grpc, tmp_path, monkeypatch):
        """``show_progress=False`` does not create a bar."""
        (tmp_path / "p.bin").write_bytes(b"x")
        tqdm_cls = MagicMock()
        monkeypatch.setattr(wc.tqdm, "tqdm", tqdm_cls)
        _capture_uploads(grpc.stub)
        client.upload_file("p.bin", show_progress=False)
        tqdm_cls.assert_not_called()


# --------------------------------------------------------------------------- example repo


class TestUploadFileFromExampleRepo:
    """Uploading files from the example-data repository."""

    @pytest.fixture
    def download(self, monkeypatch, tmp_path):
        """Mock ``download_manager.download_file``."""
        mock = MagicMock(return_value=str(tmp_path / "downloaded.txt"))
        monkeypatch.setattr(wc.download_manager, "download_file", mock)
        return mock

    @pytest.mark.parametrize(
        "relative, directory, filename",
        [
            ("sub/dir/model.agdb", "pyworkbench/sub/dir", "model.agdb"),
            ("model.agdb", "pyworkbench/", "model.agdb"),
        ],
    )
    def test_downloads_then_uploads(
        self, client, download, monkeypatch, tmp_path, relative, directory, filename
    ):
        """The file is downloaded into the workdir and then uploaded."""
        upload = MagicMock()
        monkeypatch.setattr(client, "upload_file", upload)
        client.upload_file_from_example_repo(relative, show_progress=False)
        download.assert_called_once_with(
            filename=filename, directory=directory, destination=str(tmp_path)
        )
        upload.assert_called_once_with(download.return_value, show_progress=False)

    def test_does_nothing_when_not_connected(self, client, download):
        """Nothing is downloaded when disconnected."""
        client._disconnect()
        client.upload_file_from_example_repo("a/b.txt")
        download.assert_not_called()


# --------------------------------------------------------------------------- download_file


class TestDownloadFile:
    """Downloading files from the server."""

    def test_writes_chunks_to_workdir(self, client, grpc, tmp_path):
        """Chunks are concatenated into a file named after the requested file."""
        grpc.stub.DownloadFile.return_value = _download_responses(b"abc", b"def")
        assert client.download_file("out.txt", show_progress=False) == "out.txt"
        assert (tmp_path / "out.txt").read_bytes() == b"abcdef"
        assert grpc.stub.DownloadFile.call_args.args[0].file_name == "out.txt"

    def test_uses_target_dir(self, client, grpc, tmp_path):
        """``target_dir`` overrides the working directory."""
        target = tmp_path / "target"
        target.mkdir()
        grpc.stub.DownloadFile.return_value = _download_responses(b"x")
        client.download_file("out.txt", show_progress=False, target_dir=str(target))
        assert (target / "out.txt").read_bytes() == b"x"
        assert not (tmp_path / "out.txt").exists()

    def test_server_subdirectory_is_flattened(self, client, grpc, tmp_path):
        """Only the base name is used locally."""
        grpc.stub.DownloadFile.return_value = _download_responses(b"x")
        assert client.download_file("sub/dir/out.txt", show_progress=False) == "out.txt"
        assert grpc.stub.DownloadFile.call_args.args[0].file_name == "sub/dir/out.txt"
        assert (tmp_path / "out.txt").exists()

    def test_archive_gets_zip_extension(self, client, grpc, tmp_path):
        """Wildcards become underscores and archives get ``.zip`` appended."""
        grpc.stub.DownloadFile.return_value = _download_responses(b"PK", is_archive=True)
        assert client.download_file("*.t?t", show_progress=False) == "_.t_t.zip"
        assert (tmp_path / "_.t_t.zip").read_bytes() == b"PK"
        assert grpc.stub.DownloadFile.call_args.args[0].file_name == "*.t?t"

    def test_overwrites_existing_file(self, client, grpc, tmp_path):
        """A pre-existing local file is replaced, not appended to."""
        (tmp_path / "out.txt").write_bytes(b"old content")
        grpc.stub.DownloadFile.return_value = _download_responses(b"new")
        client.download_file("out.txt", show_progress=False)
        assert (tmp_path / "out.txt").read_bytes() == b"new"

    def test_returns_none_on_server_error(self, client, grpc, tmp_path, caplog):
        """A server error is logged and ``None`` returned."""
        grpc.stub.DownloadFile.return_value = [wb.DownloadFileResponse(error="not found")]
        assert client.download_file("out.txt", show_progress=False) is None
        assert "not found" in caplog.text
        assert not (tmp_path / "out.txt").exists()

    def test_rejects_name_escaping_target_dir(self, client, grpc, tmp_path, caplog):
        """A name resolving outside the target directory is refused before any RPC."""
        assert client.download_file("..", show_progress=False) is None
        grpc.stub.DownloadFile.assert_not_called()
        assert "Invalid file name" in caplog.text

    def test_returns_none_when_not_connected(self, client, grpc):
        """No RPC is made after disconnecting."""
        client._disconnect()
        assert client.download_file("out.txt") is None
        grpc.stub.DownloadFile.assert_not_called()

    def test_progress_bar_tracks_bytes(self, client, grpc, monkeypatch):
        """With ``show_progress`` a bar sized to ``file_size`` is updated per chunk and closed."""
        bar = MagicMock()
        tqdm_cls = MagicMock(return_value=bar)
        monkeypatch.setattr(wc.tqdm, "tqdm", tqdm_cls)
        grpc.stub.DownloadFile.return_value = _download_responses(b"ab", b"cde")
        client.download_file("out.txt")
        assert tqdm_cls.call_args.kwargs["total"] == 5
        assert [c.args[0] for c in bar.update.call_args_list] == [2, 3]
        bar.close.assert_called_once()

    def test_no_progress_bar_for_empty_file(self, client, grpc, monkeypatch):
        """No bar is created when the server reports a zero size."""
        tqdm_cls = MagicMock()
        monkeypatch.setattr(wc.tqdm, "tqdm", tqdm_cls)
        grpc.stub.DownloadFile.return_value = _download_responses()
        client.download_file("out.txt")
        tqdm_cls.assert_not_called()

    def test_retries_transient_permission_error(self, client, grpc, tmp_path, monkeypatch):
        """An intermittent ``PermissionError`` on write is retried."""
        real_open = builtins.open
        failures = iter([True])

        def flaky_open(*args, **kwargs):
            if next(failures, False):
                raise PermissionError("locked")
            return real_open(*args, **kwargs)

        monkeypatch.setattr(wc, "open", flaky_open, raising=False)
        sleep = MagicMock()
        monkeypatch.setattr(wc.time, "sleep", sleep)
        grpc.stub.DownloadFile.return_value = _download_responses(b"data")
        client.download_file("out.txt", show_progress=False)
        assert (tmp_path / "out.txt").read_bytes() == b"data"
        sleep.assert_called_once()

    def test_persistent_permission_error_is_raised(self, client, grpc, monkeypatch):
        """A write that keeps failing is surfaced to the caller after three attempts."""
        locked_open = MagicMock(side_effect=PermissionError("locked"))
        monkeypatch.setattr(wc, "open", locked_open, raising=False)
        sleep = MagicMock()
        monkeypatch.setattr(wc.time, "sleep", sleep)
        grpc.stub.DownloadFile.return_value = _download_responses(b"data")
        with pytest.raises(PermissionError):
            client.download_file("out.txt", show_progress=False)
        assert locked_open.call_count == 3
        assert sleep.call_count == 2


# --------------------------------------------------------------------------- project archive


class TestDownloadProjectArchive:
    """Archiving and downloading the project."""

    @pytest.fixture
    def mocks(self, client, monkeypatch):
        """Mock ``run_script_string`` and ``download_file`` on the client."""
        run = MagicMock(return_value=True)
        download = MagicMock()
        monkeypatch.setattr(client, "run_script_string", run)
        monkeypatch.setattr(client, "download_file", download)
        return run, download

    @pytest.mark.parametrize("include", [True, False])
    def test_archives_and_downloads(self, client, mocks, include):
        """The archive script uses the name and flag, then the ``.wbpz`` is downloaded."""
        run, download = mocks
        client.download_project_archive(
            "my_proj1", include_solution_result_files=include, show_progress=False
        )
        script = run.call_args.args[0]
        assert 'os.path.join(wd, "my_proj1.wbpj")' in script
        assert 'os.path.join(wd, "my_proj1.wbpz")' in script
        assert f"IncludeSkippedFiles={include}" in script
        download.assert_called_once_with("my_proj1.wbpz", show_progress=False)

    def test_does_not_download_when_archiving_fails(self, client, mocks, caplog):
        """A failed archive script is reported and nothing is downloaded."""
        run, download = mocks
        run.return_value = None
        client.download_project_archive("proj")
        download.assert_not_called()
        assert "Failed to create the project archive" in caplog.text

    @pytest.mark.parametrize("name", ["", "my proj", "proj.wbpz", "../proj", 'a"); Exit(); ("'])
    def test_rejects_invalid_archive_names(self, client, mocks, caplog, name):
        """Only word characters are accepted, preventing script injection."""
        run, download = mocks
        client.download_project_archive(name)
        run.assert_not_called()
        download.assert_not_called()
        assert "alphanumeric" in caplog.text


# --------------------------------------------------------------------------- solver servers


class TestSolverServers:
    """Starting and stopping solver servers attached to Workbench systems."""

    @pytest.fixture
    def run(self, client, monkeypatch):
        """Mock ``run_script_string`` on the client."""
        mock = MagicMock(return_value=50051)
        monkeypatch.setattr(client, "run_script_string", mock)
        return mock

    @pytest.mark.parametrize(
        "method, api",
        [
            ("start_mechanical_server", "LaunchMechanicalServerOnSystem"),
            ("start_sherlock_server", "LaunchSherlockServerOnSystem"),
            ("start_aedt_server", "LaunchAedtServerOnSystem"),
        ],
    )
    def test_start_returns_port_from_server(self, client, run, method, api):
        """The start methods call the matching launch API and return its port."""
        assert getattr(client, method)("SYS 1") == 50051
        script = run.call_args.args[0]
        assert f'{api}(SystemName="SYS 1")' in script
        assert "wb_script_result=json.dumps(server_port)" in script

    def test_start_mechanical_without_port_passes_no_port(self, client, run):
        """Port 0 means the server picks a port."""
        client.start_mechanical_server("SYS", port=0)
        assert "Port=" not in run.call_args.args[0]

    def test_start_mechanical_with_port_passes_port_argument(self, client, run):
        """A positive port is passed as a separate ``Port`` argument on 25.2+."""
        client.start_mechanical_server("SYS", port=5000)
        script = run.call_args.args[0]
        assert 'LaunchMechanicalServerOnSystem(SystemName="SYS", Port=5000)' in script

    def test_start_aedt_requires_272(self, client, run):
        """AEDT servers are only launched on 27.2 or later."""
        client.start_aedt_server("SYS")
        assert "GetFrameworkVersion()) >= 27.2" in run.call_args.args[0]

    def test_start_fluent_downloads_server_info(self, client, run, monkeypatch, tmp_path):
        """The server-info file replaces any stale local copy and its local path is returned."""
        run.return_value = "server_info-123.txt"
        stale = tmp_path / "server_info-123.txt"
        stale.write_text("stale")

        def fake_download(name, show_progress):
            assert not stale.exists()
            stale.write_text("fresh")
            return name

        download = MagicMock(side_effect=fake_download)
        monkeypatch.setattr(client, "download_file", download)
        path = client.start_fluent_server("FFF")
        assert path == os.path.join(str(tmp_path), "server_info-123.txt")
        assert stale.read_text() == "fresh"
        assert 'LaunchFluentServerOnSystem(SystemName="FFF")' in run.call_args.args[0]
        download.assert_called_once_with("server_info-123.txt", show_progress=False)

    @pytest.mark.parametrize(
        "method, api, min_version",
        [
            ("stop_mechanical_server", "StopMechanicalServerOnSystem", "25.2"),
            ("stop_fluent_server", "StopFluentServerOnSystem", "25.2"),
            ("stop_sherlock_server", "StopSherlockServerOnSystem", "25.2"),
            ("stop_aedt_server", "StopAedtServerOnSystem", "27.2"),
        ],
    )
    def test_stop_calls_version_gated_api(self, client, run, method, api, min_version):
        """The stop methods call the matching API, guarded by the server version."""
        assert getattr(client, method)("SYS") is None
        script = run.call_args.args[0]
        assert f'{api}(SystemName="SYS")' in script
        assert f"GetFrameworkVersion()) >= {min_version}" in script


# --------------------------------------------------------------------------- logging


class TestLogging:
    """Console and file logging configuration."""

    @pytest.mark.parametrize(
        "level, expected",
        [
            ("debug", logging.DEBUG),
            ("info", logging.INFO),
            ("Warning", logging.WARNING),
            ("error", logging.ERROR),
            ("critical", logging.CRITICAL),
            ("fatal", logging.CRITICAL),
            ("none", logging.NOTSET),
            ("bogus", logging.NOTSET),
        ],
    )
    def test_set_console_log_level(self, client, level, expected):
        """The console handler level follows the requested level."""
        client.set_console_log_level(level)
        assert client._WorkbenchClient__log_console_handler.level == expected

    def test_set_log_file_captures_server_logs(self, client, grpc, script_response, tmp_path):
        """Server logs of every level are written to the log file until it is reset."""
        log = tmp_path / "wb.log"
        client.set_log_file(str(log))
        grpc.stub.RunScript.return_value = [
            script_response(result=1, logs=[(wb.LOG_DEBUG, "first")])
        ]
        client.run_script_string("x")
        client.reset_log_file()
        grpc.stub.RunScript.return_value = [
            script_response(result=1, logs=[(wb.LOG_ERROR, "second")])
        ]
        client.run_script_string("y")
        assert log.read_text().splitlines() == ["DEBUG: first"]

    def test_set_log_file_replaces_previous_file(self, client, grpc, script_response, tmp_path):
        """Setting a new log file stops writing to the old one."""
        old, new = tmp_path / "old.log", tmp_path / "new.log"
        client.set_log_file(str(old))
        client.set_log_file(str(new))
        grpc.stub.RunScript.return_value = [script_response(result=1, logs=[(wb.LOG_INFO, "m")])]
        client.run_script_string("x")
        client.reset_log_file()
        assert old.read_text() == ""
        assert new.read_text().splitlines() == ["INFO: m"]

    def test_set_log_file_appends(self, client, grpc, script_response, tmp_path):
        """An existing log file is appended to."""
        log = tmp_path / "wb.log"
        log.write_text("INFO: earlier\n")
        client.set_log_file(str(log))
        grpc.stub.RunScript.return_value = [script_response(result=1, logs=[(wb.LOG_INFO, "m")])]
        client.run_script_string("x")
        client.reset_log_file()
        assert log.read_text().splitlines() == ["INFO: earlier", "INFO: m"]

    def test_reset_log_file_without_file_is_noop(self, client):
        """Resetting when no file is set does nothing."""
        client.reset_log_file()
        client.reset_log_file()

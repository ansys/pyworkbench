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

"""Shared fixtures for PyWorkbench unit tests."""

import json
import logging
from unittest.mock import MagicMock

import pytest

from ansys.api.workbench.v0 import workbench_pb2 as wb
from ansys.workbench.core import workbench_client as wc


class RecordingHandler(logging.Handler):
    """Logging handler that keeps every emitted record."""

    def __init__(self):
        """Create an empty recording handler."""
        super().__init__(level=logging.DEBUG)
        self.records = []

    def emit(self, record):
        """Store the record."""
        self.records.append(record)


def build_script_response(result=None, error=None, logs=()):
    """Build a ``RunScriptResponse`` message.

    ``result`` is JSON-encoded the way the server encodes ``wb_script_result``.
    ``logs`` is a sequence of ``(server_level, message)`` tuples.
    """
    response = wb.RunScriptResponse()
    if result is not None:
        response.result.result = json.dumps(result)
    if error is not None:
        response.result.error = error
    for level, message in logs:
        response.log.messages.append(wb.LogEntry(level=level, message=message))
    return response


@pytest.fixture
def script_response():
    """Return the ``RunScriptResponse`` builder."""
    return build_script_response


@pytest.fixture(autouse=True)
def isolate_wb_logger():
    """Remove handlers that clients attach to the shared ``WB`` logger during a test."""
    logger = logging.getLogger("WB")
    original = list(logger.handlers)
    yield
    for handler in list(logger.handlers):
        if handler not in original:
            logger.removeHandler(handler)
            handler.close()


@pytest.fixture
def wb_log_records():
    """Collect records emitted on the ``WB`` logger (which does not propagate)."""
    handler = RecordingHandler()
    logger = logging.getLogger("WB")
    logger.addHandler(handler)
    yield handler.records
    logger.removeHandler(handler)


@pytest.fixture
def grpc(monkeypatch):
    """Replace channel creation and the gRPC stub with mocks."""
    channel = MagicMock(name="channel")
    stub = MagicMock(name="stub")
    create_channel = MagicMock(name="create_channel", return_value=channel)
    stub_cls = MagicMock(name="WorkbenchServiceStub", return_value=stub)
    monkeypatch.setattr(wc, "create_channel", create_channel)
    monkeypatch.setattr(wc, "WorkbenchServiceStub", stub_cls)
    return MagicMock(channel=channel, stub=stub, create_channel=create_channel, stub_cls=stub_cls)


@pytest.fixture
def client(grpc, tmp_path):
    """Return a ``WorkbenchClient`` connected to a mocked server, using ``tmp_path`` as workdir."""
    c = wc.WorkbenchClient(str(tmp_path), "localhost", 5000, "insecure")
    c._connect()
    return c

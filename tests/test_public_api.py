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

"""Unit tests for the public API and package exports."""

import importlib.metadata
import tempfile
from unittest.mock import MagicMock

import pytest

import ansys.workbench.core as core
from ansys.workbench.core import public_api
from ansys.workbench.core.public_api import (
    ClientWrapper,
    LaunchWorkbench,
    connect_workbench,
    launch_workbench,
)
from ansys.workbench.core.workbench_client import WorkbenchClient


@pytest.fixture
def launcher(monkeypatch):
    """Replace ``Launcher`` with a mock that reports a successful launch on port 5000."""
    instance = MagicMock(name="launcher")
    instance.launch.return_value = (5000, "wnua")
    monkeypatch.setattr(public_api, "Launcher", MagicMock(return_value=instance))
    return instance


@pytest.fixture
def atexit_register(monkeypatch):
    """Prevent real ``atexit`` registrations."""
    register = MagicMock()
    monkeypatch.setattr(public_api.atexit, "register", register)
    return register


def _fake_server(version):
    """Return a ``run_script_string`` replacement that answers version queries."""

    def run(script, *args, **kwargs):
        return version if "GetFrameworkVersion" in script else None

    return MagicMock(side_effect=run)


# --------------------------------------------------------------------------- package


def test_package_exports_public_functions():
    """The package root exposes the public entry points."""
    assert core.launch_workbench is launch_workbench
    assert core.connect_workbench is connect_workbench
    assert public_api.__all__ == ["launch_workbench", "connect_workbench"]


def test_package_version_matches_metadata():
    """``__version__`` comes from the installed distribution metadata."""
    assert core.__version__ == importlib.metadata.version("ansys-workbench-core")


# --------------------------------------------------------------------------- ClientWrapper


class TestClientWrapper:
    """Connecting to an existing server."""

    def test_defaults(self, grpc):
        """Defaults are localhost, the system temp dir, and mTLS; the client connects."""
        client = ClientWrapper(5000)
        assert isinstance(client, WorkbenchClient)
        assert client.workdir == tempfile.gettempdir()
        grpc.create_channel.assert_called_once_with(
            host="localhost", port=5000, transport_mode="mtls", certs_dir=None, grpc_options=None
        )
        assert client._is_connected()

    def test_custom_arguments(self, grpc, tmp_path):
        """Explicit arguments are forwarded."""
        client = ClientWrapper(6000, client_workdir=str(tmp_path), host="h", security="wnua")
        assert client.workdir == str(tmp_path)
        grpc.create_channel.assert_called_once_with(
            host="h", port=6000, transport_mode="wnua", certs_dir=None, grpc_options=None
        )

    def test_exit_disconnects_once(self, grpc):
        """``exit`` closes the channel; repeated calls are harmless."""
        client = ClientWrapper(5000)
        client.exit()
        client.exit()
        grpc.channel.close.assert_called_once()
        assert not client._is_connected()

    def test_connect_workbench(self, grpc, tmp_path):
        """``connect_workbench`` returns a connected ``ClientWrapper``."""
        client = connect_workbench(
            7000, client_workdir=str(tmp_path), host="h", security="insecure"
        )
        assert isinstance(client, ClientWrapper)
        assert client.workdir == str(tmp_path)
        grpc.create_channel.assert_called_once_with(
            host="h", port=7000, transport_mode="insecure", certs_dir=None, grpc_options=None
        )

    def test_connect_workbench_defaults(self, grpc):
        """``connect_workbench`` defaults to localhost and mTLS."""
        connect_workbench(7000)
        kwargs = grpc.create_channel.call_args.kwargs
        assert (kwargs["host"], kwargs["transport_mode"]) == ("localhost", "mtls")


# --------------------------------------------------------------------------- LaunchWorkbench


class TestLaunchWorkbench:
    """Launching a server and connecting to it."""

    def test_launches_and_connects(self, grpc, launcher, atexit_register, tmp_path):
        """Launch arguments are forwarded and the client connects with the returned settings."""
        wb = LaunchWorkbench(
            show_gui=False,
            version="261",
            client_workdir=str(tmp_path),
            server_workdir="C:/server",
            port=1234,
            use_insecure_connection=False,
            host="h",
            username="u",
            password="p",
        )
        launcher.launch.assert_called_once_with(
            "261", False, "C:/server", 1234, False, "h", "u", "p"
        )
        grpc.create_channel.assert_called_once_with(
            host="h", port=5000, transport_mode="wnua", certs_dir=None, grpc_options=None
        )
        assert wb.workdir == str(tmp_path)
        atexit_register.assert_called_once_with(wb.exit)

    def test_defaults(self, grpc, launcher, atexit_register):
        """Defaults launch locally with the GUI and an automatic port."""
        LaunchWorkbench()
        launcher.launch.assert_called_once_with(None, True, None, -1, False, None, None, None)
        assert grpc.create_channel.call_args.kwargs["host"] == "localhost"

    @pytest.mark.parametrize("port", [None, 0, -1])
    def test_launch_failure_raises(self, grpc, launcher, atexit_register, port):
        """A missing or non-positive port is reported and nothing is connected."""
        launcher.launch.return_value = (port, "wnua")
        with pytest.raises(Exception, match="Failed to launch Ansys Workbench service"):
            LaunchWorkbench()
        grpc.create_channel.assert_not_called()
        atexit_register.assert_not_called()

    def test_insecure_connection_prints_warning(self, grpc, launcher, atexit_register, capsys):
        """Insecure launches warn the user."""
        launcher.launch.return_value = (5000, "insecure")
        LaunchWorkbench(use_insecure_connection=True)
        assert "insecure connection is not recommended" in capsys.readouterr().out

    def test_secure_connection_prints_nothing(self, grpc, launcher, atexit_register, capsys):
        """Secure launches do not print the warning."""
        LaunchWorkbench()
        assert capsys.readouterr().out == ""

    def test_exit_on_252_or_later_asks_server_to_exit(
        self, grpc, launcher, atexit_register, monkeypatch
    ):
        """On 25.2+ the server exits itself; the launcher does not kill it."""
        wb = LaunchWorkbench()
        run = _fake_server("25.2")
        monkeypatch.setattr(wb, "run_script_string", run)
        wb.exit()
        scripts = [c.args[0] for c in run.call_args_list]
        assert scripts[0] == "Reset()"
        assert scripts[-1] == "internal_wbexit()"
        launcher.exit.assert_not_called()
        grpc.channel.close.assert_called_once()

    def test_exit_before_252_terminates_process(self, grpc, launcher, atexit_register, monkeypatch):
        """Before 25.2 the launcher terminates the server process."""
        wb = LaunchWorkbench()
        run = _fake_server("25.1")
        monkeypatch.setattr(wb, "run_script_string", run)
        wb.exit()
        scripts = [c.args[0] for c in run.call_args_list]
        assert scripts[0] == "Reset()"
        assert "internal_wbexit()" not in scripts
        launcher.exit.assert_called_once()
        grpc.channel.close.assert_called_once()

    def test_exit_twice_is_noop(self, grpc, launcher, atexit_register, monkeypatch):
        """The second ``exit`` (for example from ``atexit``) does nothing."""
        wb = LaunchWorkbench()
        run = _fake_server("26.1")
        monkeypatch.setattr(wb, "run_script_string", run)
        wb.exit()
        calls = run.call_count
        wb.exit()
        assert run.call_count == calls
        grpc.channel.close.assert_called_once()


def test_launch_workbench_forwards_arguments(monkeypatch):
    """``launch_workbench`` passes every argument through to ``LaunchWorkbench``."""
    cls = MagicMock()
    monkeypatch.setattr(public_api, "LaunchWorkbench", cls)
    result = launch_workbench(
        show_gui=False,
        version="271",
        client_workdir="cw",
        server_workdir="sw",
        port=99,
        use_insecure_connection=True,
        host="h",
        username="u",
        password="p",
    )
    assert result is cls.return_value
    cls.assert_called_once_with(False, "271", "cw", "sw", 99, True, "h", "u", "p")


def test_launch_workbench_defaults(monkeypatch):
    """``launch_workbench`` defaults match ``LaunchWorkbench``."""
    cls = MagicMock()
    monkeypatch.setattr(public_api, "LaunchWorkbench", cls)
    launch_workbench()
    cls.assert_called_once_with(True, None, None, None, -1, False, None, None, None)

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

"""Unit tests for ``Launcher``.

Windows is simulated with a fake ``wmi`` module and Linux with a fake ``libc``
and ``subprocess.Popen``, so both code paths run on any platform.
"""

import itertools
import logging
import os
import subprocess
import sys
import types
from types import SimpleNamespace
from unittest.mock import MagicMock, PropertyMock

import pytest

from ansys.workbench.core import workbench_launcher as wl
from ansys.workbench.core.workbench_launcher import Launcher

PREFIX = "0123abcd"
PORT_VAR = "ANSYS_FRAMEWORK_SERVER_PORT"
INSTALL = os.path.join("ansys_inc", "v271")
ADDIN_CHECK = (
    " if __scriptingEngine__.CommandContext.AddinManager.GetAddin("
    "'Ansys.RemoteWB.Addin').Version.Major > 1 else "
)


def _executable(install, platform_dir, exe):
    return os.path.join(install, "Framework", "bin", os.path.join(platform_dir, exe))


@pytest.fixture(autouse=True)
def deterministic(monkeypatch):
    """Fix the environment prefix and make polling instantaneous."""
    monkeypatch.setattr(wl.uuid, "uuid4", lambda: SimpleNamespace(hex=PREFIX))
    sleep = MagicMock()
    monkeypatch.setattr(wl.time, "sleep", sleep)
    return sleep


@pytest.fixture(autouse=True)
def isfile(monkeypatch):
    """Pretend the Workbench executable exists without touching the real ``os.path``."""
    fake = MagicMock(return_value=True)
    fake_os = SimpleNamespace(path=SimpleNamespace(join=os.path.join, isfile=fake))
    monkeypatch.setattr(wl, "os", fake_os)
    return fake


class FakeWindows:
    """Fake ``wmi`` module backed by a configurable environment and process table."""

    def __init__(self):
        """Create a fake with Workbench 27.1 installed and a server port already published."""
        self.env = {"AWP_ROOT271": INSTALL, PORT_VAR: PREFIX + "12345"}
        self.root = MagicMock(ProcessId=4321, ParentProcessId=1, Name="RunWB2.exe")
        self.processes = [self.root]
        self.module = types.ModuleType("wmi")
        self.module.x_wmi = type("x_wmi", (Exception,), {})
        self.connection = MagicMock(name="wmi_connection")
        self.module.WMI = MagicMock(return_value=self.connection)
        self.connection.Win32_Environment.side_effect = self.environment
        self.connection.Win32_Process.side_effect = lambda: list(self.processes)
        self.connection.Win32_Process.Create.return_value = (4321, 0)

    def environment(self):
        """Return the environment as WMI ``Win32_Environment`` objects."""
        return [SimpleNamespace(Name=k, VariableValue=v) for k, v in self.env.items()]

    @property
    def command_line(self):
        """Command line passed to ``Win32_Process.Create``."""
        return self.connection.Win32_Process.Create.call_args.kwargs["CommandLine"]


@pytest.fixture
def windows(monkeypatch):
    """Simulate Windows with a fake ``wmi`` module."""
    fake = FakeWindows()
    monkeypatch.setattr(wl.platform, "system", lambda: "Windows")
    monkeypatch.setitem(sys.modules, "wmi", fake.module)
    return fake


class FakeLinux:
    """Fake ``libc`` and ``subprocess.Popen``."""

    def __init__(self):
        """Create a fake with Workbench 27.1 installed that prints its port on stdout."""
        self.env = {"AWP_ROOT271": INSTALL}
        self.stdout = ["Starting...\n", f"{PORT_VAR}={PREFIX}12345\n", "more output\n"]
        self.libc = MagicMock(name="libc")
        self.libc.getenv.side_effect = self.getenv
        self.process = MagicMock(name="process", pid=999)
        self.popen = MagicMock(side_effect=self.start)

    def getenv(self, key):
        """Mimic ``libc.getenv`` returning bytes or ``None``."""
        value = self.env.get(key.decode("utf-8"))
        return value.encode("utf-8") if value is not None else None

    def start(self, *args, **kwargs):
        """Return the fake process with the configured stdout."""
        self.process.stdout = iter(self.stdout)
        return self.process


@pytest.fixture
def linux(monkeypatch):
    """Simulate Linux with a fake ``libc`` and ``Popen``."""
    fake = FakeLinux()
    monkeypatch.setattr(wl.platform, "system", lambda: "Linux")
    monkeypatch.setattr(wl.ctypes, "CDLL", MagicMock(return_value=fake.libc))
    monkeypatch.setattr(wl.subprocess, "Popen", fake.popen)
    return fake


# --------------------------------------------------------------------------- construction


class TestInit:
    """Platform detection in the constructor."""

    def test_windows_uses_wmi(self, windows):
        """On Windows the ``wmi`` module is used and no libc is loaded."""
        launcher = Launcher()
        assert launcher._wmi is windows.module
        assert launcher._libc is None
        assert launcher._process_id == -1

    def test_linux_loads_libc(self, linux):
        """On Linux ``libc.so.6`` is loaded and ``wmi`` is not used."""
        launcher = Launcher()
        wl.ctypes.CDLL.assert_called_once_with("libc.so.6")
        assert launcher._libc is linux.libc
        assert launcher._wmi is None

    def test_windows_without_wmi_raises(self, windows, monkeypatch):
        """A ``wmi`` module that does not load properly is reported."""
        monkeypatch.setitem(sys.modules, "wmi", False)
        with pytest.raises(Exception, match="WMI does not exist"):
            Launcher()

    def test_linux_without_libc_raises(self, linux, monkeypatch):
        """Failing to load libc is reported."""
        monkeypatch.setattr(wl.ctypes, "CDLL", MagicMock(side_effect=OSError("no libc")))
        with pytest.raises(Exception, match="ctypes"):
            Launcher()

    def test_exit_before_launch_is_noop(self, windows):
        """Calling ``exit`` on a launcher that never launched does nothing."""
        Launcher().exit()


# --------------------------------------------------------------------------- argument checks


class TestLaunchValidation:
    """Argument validation performed before anything is started."""

    @pytest.mark.parametrize(
        "version", ["24", "2421", "abc", "2a1", "142", "402", "243", "250", "241", "232"]
    )
    def test_invalid_version_is_rejected(self, windows, version):
        """Versions must be three digits, 2xx/3xx, end in 1 or 2, and be at least 242."""
        with pytest.raises(Exception, match=f"Invalid Ansys version: {version}"):
            Launcher().launch(version=version)
        windows.module.WMI.assert_not_called()

    @pytest.mark.parametrize("version", ["242", "251", "252", "261", "271", "272", "301"])
    def test_valid_version_is_accepted(self, windows, version):
        """Well-formed versions launch the matching installation."""
        windows.env = {f"AWP_ROOT{version}": INSTALL, PORT_VAR: PREFIX + "1"}
        assert Launcher().launch(version=version) == (1, "wnua")

    @pytest.mark.parametrize("username, password", [(None, "pw"), ("user", None), (None, None)])
    def test_remote_launch_requires_credentials(self, windows, username, password):
        """Both a username and a password are needed for remote hosts."""
        with pytest.raises(Exception, match="Username and password"):
            Launcher().launch(host="remote", username=username, password=password)
        windows.module.WMI.assert_not_called()

    def test_remote_launch_from_linux_is_rejected(self, linux):
        """Remote launching requires WMI and therefore Windows."""
        with pytest.raises(Exception, match="from Linux is not supported"):
            Launcher().launch(host="remote", username="u", password="p")
        linux.popen.assert_not_called()

    def test_local_wmi_failure_raises(self, windows):
        """A local WMI failure is reported."""
        windows.module.WMI.side_effect = windows.module.x_wmi()
        with pytest.raises(Exception, match="local computer"):
            Launcher().launch()

    def test_remote_wmi_failure_names_host(self, windows):
        """A remote WMI failure names the host."""
        windows.module.WMI.side_effect = windows.module.x_wmi()
        with pytest.raises(Exception, match="remote machine farhost"):
            Launcher().launch(host="farhost", username="u", password="p")

    def test_missing_requested_version_raises(self, windows):
        """An explicitly requested version that is not installed is reported."""
        with pytest.raises(Exception, match="Ansys 261 installation is not found"):
            Launcher().launch(version="261")
        windows.connection.Win32_Process.Create.assert_not_called()

    def test_no_installation_raises(self, windows):
        """Without any ``AWP_ROOTxxx`` variable the launch fails."""
        windows.env = {}
        with pytest.raises(Exception, match="No Ansys installation"):
            Launcher().launch()

    def test_old_version_on_linux_is_rejected(self, linux):
        """Workbench 25.1 and older cannot be launched on Linux."""
        linux.env = {"AWP_ROOT251": INSTALL}
        with pytest.raises(Exception, match="25.1 or below on Linux"):
            Launcher().launch(version="251")
        linux.popen.assert_not_called()

    def test_missing_local_executable_on_windows_raises(self, windows, isfile):
        """A local launch fails if ``AWP_ROOTxxx`` does not lead to ``RunWB2.exe``."""
        isfile.return_value = False
        exe = _executable(INSTALL, "Win64", "RunWB2.exe")
        with pytest.raises(Exception, match="Workbench executable is not found"):
            Launcher().launch()
        isfile.assert_called_once_with(exe)
        windows.connection.Win32_Process.Create.assert_not_called()

    def test_missing_local_executable_on_linux_raises(self, linux, isfile):
        """A local launch fails if ``AWP_ROOTxxx`` does not lead to ``runwb2``."""
        isfile.return_value = False
        with pytest.raises(Exception, match="AWP_ROOT271 points to a valid"):
            Launcher().launch()
        isfile.assert_called_once_with(_executable(INSTALL, "Linux64", "runwb2"))
        linux.popen.assert_not_called()

    def test_executable_with_double_quote_is_rejected(self, windows):
        """A double quote in the install path would break the quoted command line."""
        windows.env["AWP_ROOT271"] = 'ansys"inc'
        with pytest.raises(Exception, match="must not contain double quote"):
            Launcher().launch()
        windows.connection.Win32_Process.Create.assert_not_called()

    @pytest.mark.parametrize(
        "server_workdir",
        ["C:/work'dir", 'C:/work"dir', "C:/work(dir)", "C:/a;b", "C:/a\nb", "C:/a\x00b", ""],
    )
    def test_invalid_server_workdir_is_rejected(self, windows, server_workdir):
        """Characters outside the allow list cannot be embedded in the start command."""
        with pytest.raises(ValueError, match="Invalid server_workdir"):
            Launcher().launch(server_workdir=server_workdir)
        windows.connection.Win32_Process.Create.assert_not_called()


# --------------------------------------------------------------------------- Windows launch


class TestLaunchWindows:
    """Launching through WMI."""

    def test_local_launch_command_line_and_result(self, windows):
        """A default local launch starts RunWB2 in UI mode with WNUA security."""
        launcher = Launcher()
        assert launcher.launch() == (12345, "wnua")
        windows.module.WMI.assert_called_once_with()
        cmd1 = f"StartServer(EnvironmentPrefix='{PREFIX}')"
        cmd2 = f"StartServer(EnvironmentPrefix='{PREFIX}',Security='wnua')"
        exe = _executable(INSTALL, "Win64", "RunWB2.exe")
        assert windows.command_line == f'"{exe}" -I -E "{cmd2}{ADDIN_CHECK}{cmd1}"'
        startup = windows.connection.Win32_ProcessStartup.new
        startup.assert_called_once_with(ShowWindow=1)
        create_kwargs = windows.connection.Win32_Process.Create.call_args.kwargs
        assert create_kwargs["ProcessStartupInformation"] is startup.return_value
        assert launcher._process_id == 4321
        assert launcher._process is windows.root

    def test_batch_mode(self, windows):
        """Without the GUI Workbench is started with ``--start-and-wait -nowindow``."""
        Launcher().launch(show_gui=False)
        assert " --start-and-wait -nowindow -E " in windows.command_line
        assert " -I " not in windows.command_line

    def test_insecure_connection(self, windows):
        """``use_insecure_connection`` selects insecure transport."""
        assert Launcher().launch(use_insecure_connection=True) == (12345, "insecure")
        assert "Security='insecure'" in windows.command_line

    def test_server_workdir_uses_forward_slashes(self, windows):
        """The working directory is passed to both start commands with forward slashes."""
        Launcher().launch(server_workdir="C:\\work\\dir")
        assert windows.command_line.count(",WorkingDirectory='C:/work/dir'") == 2

    def test_server_workdir_allows_unicode_and_spaces(self, windows):
        """Non-ASCII letters, spaces, and ``_ . : -`` are accepted."""
        Launcher().launch(server_workdir="C:\\Users\\José\\my work_dir-1.0")
        assert ",WorkingDirectory='C:/Users/José/my work_dir-1.0'" in windows.command_line

    def test_executable_path_with_spaces_is_quoted(self, windows):
        """The executable is quoted so CreateProcess does not split it at spaces."""
        install = os.path.join("C:" + os.sep, "Program Files", "ANSYS Inc", "v271")
        windows.env["AWP_ROOT271"] = install
        Launcher().launch()
        exe = _executable(install, "Win64", "RunWB2.exe")
        assert windows.command_line.startswith(f'"{exe}" -I -E ')

    def test_port_to_use(self, windows):
        """A positive port is requested in both start commands."""
        Launcher().launch(port_to_use=50100)
        assert windows.command_line.count(",PortToUse=50100") == 2

    def test_non_positive_port_is_not_requested(self, windows):
        """The default port lets Workbench choose."""
        Launcher().launch(port_to_use=-1)
        assert "PortToUse" not in windows.command_line

    def test_remote_launch(self, windows, capsys, isfile):
        """Remote launches use the credentials, mTLS, and allow remote connections."""
        assert Launcher().launch(host="farhost", username="u", password="p") == (12345, "mtls")
        isfile.assert_not_called()
        windows.module.WMI.assert_called_once_with("farhost", user="u", password="p")
        assert "Security='mtls',AllowRemoteConnection=True)" in windows.command_line
        assert "remote access" in capsys.readouterr().out

    def test_remote_insecure_launch(self, windows):
        """Insecure transport takes precedence over mTLS for remote launches."""
        port, security = Launcher().launch(
            host="farhost", username="u", password="p", use_insecure_connection=True
        )
        assert security == "insecure"

    def test_latest_installed_version_is_chosen(self, windows):
        """Without a version the newest known installation is used."""
        newer = os.path.join("ansys_inc", "v261")
        windows.env = {
            "AWP_ROOT252": os.path.join("ansys_inc", "v252"),
            "AWP_ROOT261": newer,
            PORT_VAR: PREFIX + "1",
        }
        Launcher().launch()
        exe = _executable(newer, "Win64", "RunWB2.exe")
        assert windows.command_line.startswith(f'"{exe}" ')

    def test_requested_version_is_used(self, windows):
        """An explicit version wins over newer installations."""
        older = os.path.join("ansys_inc", "v252")
        windows.env = {"AWP_ROOT252": older, "AWP_ROOT272": "newer", PORT_VAR: PREFIX + "1"}
        Launcher().launch(version="252")
        exe = _executable(older, "Win64", "RunWB2.exe")
        assert windows.command_line.startswith(f'"{exe}" ')

    def test_waits_until_port_is_published(self, windows, deterministic):
        """The port variable is polled until it appears."""
        published = itertools.count()

        def environment():
            env = {"AWP_ROOT271": INSTALL}
            # Two lookups find the install (272 then 271), then two polls miss the port.
            if next(published) >= 4:
                env[PORT_VAR] = PREFIX + "777"
            return [SimpleNamespace(Name=k, VariableValue=v) for k, v in env.items()]

        windows.connection.Win32_Environment.side_effect = environment
        assert Launcher().launch() == (777, "wnua")
        assert deterministic.call_count == 2

    @pytest.mark.parametrize("published", [None, "otherprefix12345"])
    def test_times_out_without_matching_port(self, windows, monkeypatch, caplog, published):
        """A missing port, or one with another launch's prefix, times out after 8 minutes."""
        windows.env = {"AWP_ROOT271": INSTALL}
        if published:
            windows.env[PORT_VAR] = published
        clock = itertools.count(0, 300)
        monkeypatch.setattr(wl.time, "time", lambda: next(clock))
        assert Launcher().launch() == (0, "wnua")
        assert "timeout" in caplog.text

    def test_process_creation_failure(self, windows, deterministic, caplog):
        """A non-zero WMI result aborts without polling for a port."""
        windows.connection.Win32_Process.Create.return_value = (None, 9)
        launcher = Launcher()
        assert launcher.launch() == (0, "wnua")
        assert launcher._process_id == -1
        deterministic.assert_not_called()
        assert "failed to launch" in caplog.text


# --------------------------------------------------------------------------- Linux launch


class TestLaunchLinux:
    """Launching through ``subprocess``."""

    def test_local_launch_arguments_and_result(self, linux):
        """A default launch runs ``runwb2`` with an unquoted command and mTLS security."""
        launcher = Launcher()
        assert launcher.launch() == (12345, "mtls")
        cmd1 = f"StartServer(EnvironmentPrefix='{PREFIX}')"
        cmd2 = f"StartServer(EnvironmentPrefix='{PREFIX}',Security='mtls')"
        linux.popen.assert_called_once_with(
            [
                _executable(INSTALL, "Linux64", "runwb2"),
                "-I",
                "-E",
                f"{cmd2}{ADDIN_CHECK}{cmd1}",
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        assert launcher._process_id == 999
        assert launcher._process is linux.process

    def test_batch_mode(self, linux):
        """Without the GUI Workbench is started with ``--start-and-wait -nowindow``."""
        Launcher().launch(show_gui=False)
        assert linux.popen.call_args.args[0][1:4] == ["--start-and-wait", "-nowindow", "-E"]

    def test_insecure_connection(self, linux):
        """``use_insecure_connection`` selects insecure transport."""
        assert Launcher().launch(use_insecure_connection=True) == (12345, "insecure")
        assert "Security='insecure'" in linux.popen.call_args.args[0][-1]

    def test_executable_path_with_spaces_is_not_quoted(self, linux):
        """Popen receives an argument list, so the executable must not be quoted."""
        install = os.path.join(os.sep + "opt", "ansys inc", "v271")
        linux.env["AWP_ROOT271"] = install
        Launcher().launch()
        assert linux.popen.call_args.args[0][0] == _executable(install, "Linux64", "runwb2")

    def test_reads_version_from_libc(self, linux):
        """Installation lookup goes through ``libc.getenv``."""
        Launcher().launch(version="271")
        linux.libc.getenv.assert_any_call(b"AWP_ROOT271")

    def test_environment_lookup_without_libc_raises(self, linux):
        """Looking up the environment needs either WMI or libc."""
        launcher = Launcher()
        launcher._libc = None
        with pytest.raises(Exception, match="Code path is unexpected"):
            launcher.launch()
        linux.popen.assert_not_called()

    def test_no_port_in_output(self, linux, caplog):
        """If the process ends without printing its port the launch fails."""
        linux.stdout = ["Starting...\n", "Exiting\n"]
        assert Launcher().launch() == (0, "mtls")
        assert "Failed to retrieve the port" in caplog.text


# --------------------------------------------------------------------------- exit


class TestExit:
    """Shutting down a launched server."""

    def test_windows_terminates_process_tree_children_first(self, windows):
        """Descendants are terminated deepest-first, then the root; others are left alone."""
        order = []

        def proc(pid, parent, name):
            p = MagicMock(ProcessId=pid, ParentProcessId=parent, Name=name)
            p.Terminate.side_effect = lambda: order.append(name)
            return p

        windows.root.Terminate.side_effect = lambda: order.append("root")
        windows.processes += [
            proc(5000, 4321, "child_a"),
            proc(5001, 4321, "child_b"),
            proc(6000, 5000, "grandchild"),
            proc(7000, 1, "unrelated"),
            proc(8000, None, "orphan"),
        ]
        launcher = Launcher()
        launcher.launch()
        launcher.exit()
        assert order[0] == "grandchild"
        assert sorted(order[1:3]) == ["child_a", "child_b"]
        assert order[3:] == ["root"]
        assert (launcher._process, launcher._process_id, launcher._wmi_connection) == (
            None,
            -1,
            None,
        )

    def test_windows_continues_when_a_child_cannot_be_terminated(self, windows):
        """A failing child termination does not prevent terminating the root."""
        child = MagicMock(ProcessId=5000, ParentProcessId=4321, Name="stuck")
        child.Terminate.side_effect = RuntimeError("access denied")
        windows.processes.append(child)
        launcher = Launcher()
        launcher.launch()
        launcher.exit()
        windows.root.Terminate.assert_called_once()

    @pytest.mark.parametrize("name", [None, ""])
    def test_windows_child_without_name_is_logged_by_process_id(self, windows, caplog, name):
        """A child with no name is reported by its process ID."""
        caplog.set_level(logging.INFO)
        child = MagicMock(ProcessId=5000, ParentProcessId=4321, Name=name)
        child.Terminate.side_effect = RuntimeError("access denied")
        windows.processes.append(child)
        launcher = Launcher()
        launcher.launch()
        launcher.exit()
        assert "Shutting down 5000 ..." in caplog.text
        assert "Failed to terminate process 5000: access denied" in caplog.text
        windows.root.Terminate.assert_called_once()

    def test_windows_child_with_unreadable_name_does_not_stop_exit(self, windows, caplog):
        """A child whose name cannot be read is reported as unknown and the root still ends."""
        caplog.set_level(logging.INFO)
        child = MagicMock(ProcessId=5000, ParentProcessId=4321)
        type(child).Name = PropertyMock(side_effect=RuntimeError("process gone"))
        windows.processes.append(child)
        launcher = Launcher()
        launcher.launch()
        launcher.exit()
        assert "Failed to terminate process unknown process: process gone" in caplog.text
        windows.root.Terminate.assert_called_once()
        assert launcher._process is None

    def test_windows_root_termination_error_is_logged(self, windows, caplog):
        """A failure to end the Workbench process is logged with its process ID."""
        caplog.set_level(logging.INFO)
        windows.root.Terminate.side_effect = RuntimeError("access denied")
        launcher = Launcher()
        launcher.launch()
        launcher.exit()
        assert "Failed to terminate Workbench process 4321: access denied" in caplog.text
        assert launcher._process is None

    def test_linux_terminates_process(self, linux):
        """On Linux the child process is terminated."""
        launcher = Launcher()
        launcher.launch()
        launcher.exit()
        linux.process.terminate.assert_called_once()
        assert launcher._process is None
        assert launcher._process_id == -1

    def test_linux_termination_error_is_swallowed(self, linux, caplog):
        """Errors while terminating are logged, not raised."""
        caplog.set_level(logging.INFO)
        linux.process.terminate.side_effect = ProcessLookupError("no such process")
        launcher = Launcher()
        launcher.launch()
        launcher.exit()
        assert "Failed to terminate Workbench process 999: no such process" in caplog.text
        assert launcher._process is None

    def test_second_exit_is_noop(self, linux):
        """Calling ``exit`` twice terminates only once."""
        launcher = Launcher()
        launcher.launch()
        launcher.exit()
        launcher.exit()
        linux.process.terminate.assert_called_once()

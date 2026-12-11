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

"""Module for launching PyWorkbench."""

import ctypes
import logging
import os
import platform
import re

# subprocess is used to launch Workbench on local Linux machine, excluding bandit warning
import subprocess  # nosec: B404
import time
import uuid

# Characters allowed in a server working directory path, after backslashes have been
# normalized to forward slashes. Unicode word characters are permitted so that paths
# containing non-ASCII user or folder names remain valid, while quotes, backslashes,
# parentheses, control characters and NUL are excluded. This prevents breaking out of
# the quoted string literal embedded in the Workbench scripting-engine command.
_SERVER_WORKDIR_PATTERN = re.compile(r"[\w./:\- ]+")


class Launcher:
    """Launch a Workbench server on a local or remote machine.

    Note that launching a server on a remote Linux machine, or on a remote Windows
    machine from a Linux machine, is not supported.

    Raises
    ------
    Exception
        If the wmi module on Windows, or the ctypes module on Linux, is not available
    """

    def __init__(self):
        self._wmi = None
        self._libc = None
        if platform.system() == "Windows":
            import wmi

            self._wmi = wmi
            if not self._wmi:
                raise Exception(
                    "Required Python module WMI does not exist or does not load properly."
                )
        else:
            try:
                self._libc = ctypes.CDLL("libc.so.6")
            except Exception:
                self._libc = None
            if not self._libc:
                raise Exception(
                    "Required Python module ctypes does not exist or does not load "
                    "libc.so.6 properly."
                )

        self._wmi_connection = None
        self._process_id = -1
        self._process = None

    def launch(
        self,
        version=None,
        show_gui=True,
        server_workdir=None,
        port_to_use=-1,
        use_insecure_connection=False,
        host=None,
        username=None,
        password=None,
    ):
        """Launch PyWorkbench server on the local or a remote computer.

        Parameters
        ----------
        version : str
            Workbench version to launch. It must be a three-digit version, such as ``242`` or later.
            The latest version available will be used if None.
        show_gui : bool, default: True
            Whether to launch Workbench in UI mode.
        server_workdir : str, default: None
            Path to a writable directory on the server. The default is ``None``,
            in which case the user preference for the Workbench temporary file folder is used.
        use_insecure_connection : bool, default: False
            whether to use insecure connection between the server and clients
        host : str, default: None
            Name or IP address of the server. The default is ``None``, which launches Workbench
            on the local computer.
        username : str, default: None
            User's login name on the server. The default is ``None``, which launches Workbench
            on the local computer.
        password : str, default: None
            User's password on the server. The default is ``None``, which launches Workbench
            on the local computer.

        Raises
        ------
        Exception
            If the Ansys version string is invalid.
            If the host is given but the username or password is missing.
            If remote launching is attempted from or onto a Linux machine
            If the wmi service on the remote Windows machine fails
            If the Ansys installation is not found.
        """
        if version and (
            len(version) != 3
            or not version.isdigit()
            or version[0] not in ["2", "3"]
            or version[2] not in ["1", "2"]
            or int(version) < 242
        ):
            raise Exception("Invalid Ansys version: " + version)

        if host and not self._wmi:
            raise Exception(
                "Launching PyWorkbench on a remote machine from Linux is not supported."
            )

        if host and (not username or not password):
            raise Exception(
                "Username and password must be specified to launch PyWorkbench on a remote machine."
            )

        security = "mtls"
        if use_insecure_connection:
            security = "insecure"
        elif not host and self._wmi:
            security = "wnua"

        if self._wmi:
            try:
                if not host:
                    self._wmi_connection = self._wmi.WMI()
                else:
                    self._wmi_connection = self._wmi.WMI(host, user=username, password=password)
                logging.info("Host connection is established.")
            except self._wmi.x_wmi:
                if host:
                    raise Exception(
                        f"Failed in initializing WMI service on the remote machine {host}. "
                        "Make sure that the remote host is a Windows machine and that "
                        "the correct credential is used."
                    )
                else:
                    raise Exception("Failed in initializing WMI service on the local computer.")

        ansys_install_path = None
        if version:
            ansys_install_path = self.__getenv("AWP_ROOT" + version)
        else:
            for version_to_check in ["272", "271", "261", "252", "251", "242"]:
                ansys_install_path = self.__getenv("AWP_ROOT" + version_to_check)
                if ansys_install_path:
                    version = version_to_check
                    break
        if ansys_install_path:
            logging.info(f"Ansys installation is found at: {ansys_install_path}")
        else:
            if version:
                raise Exception(
                    (
                        f"Ansys {version} installation is not found."
                        "Make sure that environment AWP_ROOTxxx is defined."
                    )
                )
            else:
                raise Exception(
                    (
                        "No Ansys installation is not found."
                        "Make sure that environment AWP_ROOTxxx is defined."
                    )
                )

        if not host and not self._wmi and int(version) < 252:
            raise Exception("Launching PyWorkbench 25.1 or below on Linux is not supported.")

        args = []
        if platform.system() == "Windows":
            exe_loc = os.path.join("Win64", "RunWB2.exe")
        else:
            exe_loc = os.path.join("Linux64", "runwb2")
        executable = os.path.join(ansys_install_path, "Framework", "bin", exe_loc)
        # The installation path comes from an AWP_ROOT* environment variable, so it is
        # outside this library's control. When launching locally, confirm it resolves to
        # an existing file, so that a stale or tampered variable cannot silently redirect
        # the launch to another binary. For a remote launch the path refers to the remote
        # machine and cannot be validated from here.
        if host is None and not os.path.isfile(executable):
            raise Exception(
                f"Workbench executable is not found at: {executable}. "
                f"Make sure that environment AWP_ROOT{version} points to a valid "
                "Ansys installation."
            )
        if self._wmi:
            # This path is embedded in a Windows command line string, so it must be
            # quoted: installation paths such as "C:\Program Files\ANSYS Inc\v242"
            # contain spaces, and CreateProcess would otherwise treat the text before
            # the first space as the executable and try candidate binaries such as
            # C:\Program.exe first (CWE-428, unquoted search path element).
            if '"' in executable:
                raise Exception(
                    f"Invalid Ansys installation path: {executable}. "
                    "It must not contain double quote characters."
                )
            args.append('"' + executable + '"')
        else:
            # On Linux the arguments are passed to subprocess.Popen as a list, which
            # bypasses shell parsing entirely, so no quoting must be added here.
            args.append(executable)
        if show_gui:
            args.append("-I")
        else:
            args.append("--start-and-wait")
            args.append("-nowindow")
        args.append("-E")

        # create command string
        prefix = uuid.uuid4().hex
        cmd1 = "StartServer(EnvironmentPrefix='"
        cmd1 += prefix + "'"
        if server_workdir is not None:
            # use forward slash only to avoid escaping as command line argument
            server_workdir = server_workdir.replace("\\", "/")
            # Validate against an allow list rather than rejecting known-bad characters,
            # so that the guard stays effective independently of the normalization above.
            if not _SERVER_WORKDIR_PATTERN.fullmatch(server_workdir):
                raise ValueError(
                    "Invalid server_workdir: only letters, digits, spaces and the "
                    "characters _ . / : - are allowed."
                )
            cmd1 += ",WorkingDirectory='" + server_workdir + "'"
        if port_to_use > 0:
            cmd1 += ",PortToUse=" + str(port_to_use)
        cmd2 = str(cmd1)
        cmd1 += ")"
        cmd2 += ",Security='" + security + "'"
        if host is not None:
            cmd2 += ",AllowRemoteConnection=True"
        cmd2 += ")"

        if self._wmi:
            quote_or_not = '"'  # quotes needed when constructing command line
        else:
            quote_or_not = ""
        cmd = (
            quote_or_not
            + cmd2
            + """ if __scriptingEngine__.CommandContext.AddinManager.GetAddin("""
            + """'Ansys.RemoteWB.Addin').Version.Major > 1 else """
            + cmd1
            + quote_or_not
        )
        args.append(cmd)

        command_line = " ".join(args)

        # security precaution statement
        if host is not None:
            print("""The server started will allow remote access connections to be
established, possibly permitting control of the machine and any data which resides on it.
It is highly recommended to only utilize these features on a trusted, secure network.""")

        successful = False
        process = None
        if self._wmi:
            process_startup_info = self._wmi_connection.Win32_ProcessStartup.new(ShowWindow=1)
            process_id, result = self._wmi_connection.Win32_Process.Create(
                CommandLine=command_line, ProcessStartupInformation=process_startup_info
            )
            if result == 0:
                successful = True
                self._process_id = process_id
                for p in self._wmi_connection.Win32_Process():
                    if p.ProcessId == process_id:
                        self._process = p
                        break
        else:
            # Excluding bandit warning for subprocess usage
            # as this is a controlled env
            process = subprocess.Popen(
                args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
            )  # nosec: B603
            if process:
                successful = True
                self._process_id = process.pid
                self._process = process
        if successful:
            logging.info(f"Workbench is launched successfully with process ID {self._process_id}.")
        else:
            logging.error("Workbench failed to launch on the host.")
            return 0, security

        # retrieve server port once WB is fully up running
        port = None
        timeout = 60 * 8  # set 8 minutes as upper limit for WB startup
        start_time = time.time()
        if self._wmi:
            while True:
                port = self.__getenv("ANSYS_FRAMEWORK_SERVER_PORT")
                if port and port.startswith(prefix):
                    port = port[len(prefix) :]
                    break
                else:
                    port = None
                if time.time() - start_time > timeout:
                    logging.error("Failed to start Workbench service within reasonable timeout.")
                    break
                time.sleep(10)
        else:
            for line in process.stdout:
                line = line.rstrip()
                if line.startswith("ANSYS_FRAMEWORK_SERVER_PORT="):
                    port = line[28:]
                    if port.startswith(prefix):
                        port = port[len(prefix) :]
                        break
        if not port or int(port) <= 0:
            logging.error("Failed to retrieve the port used by Workbench service.")
            return 0, security
        logging.info("Workbench service uses port: " + port)
        return int(port), security

    def __getenv(self, key):
        value = None
        if self._wmi:
            for ev in self._wmi_connection.Win32_Environment():
                if ev.Name == key:
                    value = ev.VariableValue
        elif self._libc:
            getenv = self._libc.getenv
            getenv.restype = ctypes.c_char_p
            value = getenv(key.encode("utf-8"))
            if value:
                value = value.decode("utf-8")
        else:
            raise Exception("Code path is unexpected.")
        return value

    def exit(self):
        """End the launched Workbench server."""
        if self._process:
            try:
                if self._wmi:
                    for p in self.__collect_process_tree():
                        p_name = "unknown process"
                        try:
                            p_name = p.Name or str(p.ProcessId)
                            logging.info(f"Shutting down {p_name} ...")
                            p.Terminate()
                        except Exception as ex:
                            logging.info(f"Failed to terminate process {p_name}: {ex}")
                    self._process.Terminate()
                else:
                    self._process.terminate()
            except Exception as ex:
                logging.info(f"Failed to terminate Workbench process {self._process_id}: {ex}")

        self._wmi_connection = None
        self._process_id = -1
        self._process = None

    def __collect_process_tree(self):
        # collect parent-children mapping
        children = {self._process_id: []}
        process_by_id = {}
        for p in self._wmi_connection.Win32_Process():
            process_by_id[p.ProcessId] = p
            children.setdefault(p.ProcessId, [])
            if p.ParentProcessId is None:
                continue
            children.setdefault(p.ParentProcessId, [])
            children[p.ParentProcessId].append(p.ProcessId)

        # collect related processes
        process_ids_parent_first = []
        this_level = set([self._process_id])
        while True:
            next_level = set()
            for p in this_level:
                next_level.update(children[p])
            if len(next_level) == 0:
                break
            process_ids_parent_first.append(next_level)
            this_level = next_level

        # return the processes child-first-order
        processes_child_first = []
        for pids in reversed(process_ids_parent_first):
            for pid in pids:
                processes_child_first.append(process_by_id[pid])
        return processes_child_first

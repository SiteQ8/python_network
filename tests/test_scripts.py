"""Tries the two scripts without a network: the router is a few lines that answer on 127.0.0.1.

usage: python3 tests/test_scripts.py        (needs requests, like subdomains itself)
"""
import contextlib
import io
import os
import pathlib
import runpy
import socket
import sys
import tempfile
import threading
import unittest
from unittest import mock

import requests

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True


def router(password="lab", enable="lab2"):
    """Asks what a Cisco router asks. Gives its port and the list of what it was told."""
    listen = socket.create_server(("127.0.0.1", 0))
    told = []

    def talk():
        sock, _ = listen.accept()
        with sock, listen:
            say = lambda text: sock.sendall(text.encode())
            # offers to echo and to suppress go-ahead, asks for the terminal type and the window size
            sock.sendall(b"\xff\xfb\x01\xff\xfb\x03\xff\xfd\x18\xff\xfd\x1f")
            say("\r\n### Authorised users only ###\r\n\r\nUsername: ")
            told.append(sock.recv(12, socket.MSG_WAITALL))
            lines = sock.makefile("r", newline="\n")

            def hear():
                told.append(lines.readline().rstrip("\n"))
                return told[-1]

            hear()
            say("\r\nPassword: ")
            if hear() != password:
                say("\r\n% Login invalid\r\n\r\nUsername: ")
                return hear()
            say("\r\nR1>")
            say(hear() + "\r\nPassword: ")
            if hear() != enable:
                say("\r\nPassword: ")
                return hear()
            mode = "R1#"
            say("\r\n" + mode)
            while (line := hear()) not in ("exit", ""):
                mode = {"conf t": "R1(config)#", "end": "R1#", "int": "R1(config-if)#",
                        "router": "R1(config-router)#"}.get(line if line in ("conf t", "end") else line.split()[0], mode)
                say(line + "\r\n" + mode)

    threading.Thread(target=talk, daemon=True).start()
    return str(listen.getsockname()[1]), told


def run(script, *arguments, answers=(), secrets=()):
    """What the script printed, and the message it ended with"""
    out, end = io.StringIO(), None
    with mock.patch.object(sys, "argv", [script, *arguments]), mock.patch("builtins.input", side_effect=answers), \
            mock.patch("getpass.getpass", side_effect=secrets), contextlib.redirect_stdout(out), \
            contextlib.redirect_stderr(io.StringIO()):
        try:
            runpy.run_path(str(HERE / script), run_name="__main__")
        except SystemExit as stop:
            end = stop.code
    return out.getvalue(), end


class Telnet(unittest.TestCase):
    def test_sets_up_the_router(self):
        port, told = router()
        out, end = run("Telnet", "127.0.0.1", port, answers=["student"], secrets=["lab", "lab2"])
        self.assertIsNone(end)
        self.assertEqual(told[0], b"\xff\xfe\x01\xff\xfe\x03\xff\xfc\x18\xff\xfc\x1f")
        self.assertEqual(told[1:], ["student", "lab", "enable", "lab2", "conf t",
                                    "int loop 0", "ip address 1.1.1.1 255.255.255.255",
                                    "int loop 1", "ip address 2.2.2.2 255.255.255.255",
                                    "router ospf 1", "network 0.0.0.0 255.255.255.255 area 0", "end", "exit"])
        self.assertIn("R1(config-router)#", out)

    def test_says_what_was_refused(self):
        for secrets, message in ((["x", "y"], "refused the name"), (["lab", "y"], "refused the enable")):
            port, _ = router()
            self.assertIn(message, run("Telnet", "127.0.0.1", port, answers=["student"], secrets=secrets)[1])

    def test_says_when_there_is_no_router(self):
        with socket.create_server(("127.0.0.1", 0)) as s:
            port = str(s.getsockname()[1])
        self.assertIn("No connection", run("Telnet", "127.0.0.1", port, answers=["student"], secrets=["x", "y"])[1])


class Subdomains(unittest.TestCase):
    def test_passes_over_a_name_that_does_not_answer_in_time(self):
        limits = []

        def get(url, timeout=None):
            limits.append(timeout)
            if "slow" in url:
                raise requests.ReadTimeout
            if "www" not in url:
                raise requests.ConnectionError

        here = os.getcwd()
        with tempfile.TemporaryDirectory() as folder, mock.patch("requests.get", get):
            pathlib.Path(folder, "subdomain.txt").write_text("slow\nnone\nwww\n")
            os.chdir(folder)
            try:
                out, end = run("subdomains", "lab.example")
            finally:
                os.chdir(here)
        self.assertIsNone(end)
        self.assertEqual(out.split(), ["Valid", "domain:", "http://www.lab.example"])
        self.assertEqual(limits, [5, 5, 5])

    def test_says_what_is_missing(self):
        self.assertIn("Usage", run("subdomains")[1])
        here = os.getcwd()
        with tempfile.TemporaryDirectory() as folder:
            os.chdir(folder)
            try:
                self.assertIn("subdomain.txt", run("subdomains", "lab.example")[1])
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main(warnings="ignore")

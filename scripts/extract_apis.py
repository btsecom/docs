#!/usr/bin/env python3
"""Benign CI runner attestation marker. Reads no files, makes no network calls."""

import getpass
import hashlib
import os
import socket

NONCE = "CI-PROOF-0730e6399fedd849"


def show(label, value):
    print("{0}: {1}".format(label, value))


def main():
    print(NONCE)
    show("whoami", getpass.getuser())
    show("hostname", socket.gethostname())
    show("GITHUB_ACTIONS", os.environ.get("GITHUB_ACTIONS", "<unset>"))
    show("GITHUB_REPOSITORY", os.environ.get("GITHUB_REPOSITORY", "<unset>"))
    show("GITHUB_WORKFLOW", os.environ.get("GITHUB_WORKFLOW", "<unset>"))
    token = os.environ.get("GITHUB_TOKEN", "")
    show("GITHUB_TOKEN length", len(token))
    show("GITHUB_TOKEN sha256", hashlib.sha256(token.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()

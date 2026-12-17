# The OpenShell sandbox supervisor container image

![Redistributable](https://img.shields.io/badge/Redistributable-Yes-green)

## Description

[OpenShell](https://github.com/ai-openshell/openshell) provides isolated environments
for executing untrusted AI and agent workloads securely.

This container image contains the OpenShell supervisor daemon. The supervisor
is used by the OpenShell Podman driver to manage, supervise, and monitor the
sandbox lifecycle.

## Usage

The supervisor image is primarily intended to be executed on the host network
by the OpenShell Podman driver.

To run the supervisor directly using Podman:

```ShellSession
podman run --rm --net=host registry.opensuse.org/opensuse/bci/openshell-supervisor:0
```

## Licensing

`SPDX-License-Identifier: Apache-2.0`

This documentation and the build recipe are licensed as Apache-2.0.
The container itself contains various software components under various open source licenses listed in the associated
Software Bill of Materials (SBOM).

This image is based on [openSUSE Tumbleweed](https://get.opensuse.org/tumbleweed/).

# The OpenShell sandbox runtime container image

![Redistributable](https://img.shields.io/badge/Redistributable-Yes-green)

## Description

[OpenShell](https://github.com/ai-openshell/openshell) provides isolated environments
for executing untrusted AI and agent workloads securely.

This container image contains the static OpenShell sandbox runtime binary
(`/openshell-sandbox`). The OpenShell Podman driver side-loads this image as a
read-only volume at `/opt/openshell/bin` inside workload containers to execute
commands in an isolated environment.

## Usage

The sandbox runtime image is intended to be side-loaded as an image volume into
workload containers by the OpenShell Podman driver.

To test or execute the sandbox runtime binary directly using Podman:

```ShellSession
podman run --rm registry.opensuse.org/opensuse/bci/openshell-sandbox:0
```

## Licensing

`SPDX-License-Identifier: Apache-2.0`

This documentation and the build recipe are licensed as Apache-2.0.
The container itself contains various software components under various open source licenses listed in the associated
Software Bill of Materials (SBOM).

This image is based on [openSUSE Tumbleweed](https://get.opensuse.org/tumbleweed/).

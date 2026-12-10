#!/bin/bash

set -ex

version=$(grep Version: stalwart.spec | awk '{print $NF}')
osc rm -f "stalwart-*.tar.gz"
wget "https://github.com/stalwartlabs/stalwart/archive/refs/tags/v${version}.tar.gz" -O "stalwart-${version}.tar.gz"
tar xzf "stalwart-${version}.tar.gz"
pushd "stalwart-${version}"
# this removes all proprietary code that is not under AGPL-3.0-only
python3 resources/scripts/ossify.py crates
popd
tar czf "stalwart-${version}.tar.gz" "stalwart-${version}"
rm -rf "stalwart-${version}"
osc add "stalwart-${version}.tar.gz"
osc service mr

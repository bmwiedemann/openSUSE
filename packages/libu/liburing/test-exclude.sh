# Test exclusions shared by the build-time %check and the installed run.
# The key is the test name and the value is the reason the runner shows.
# Keep this the only place the list is written. The spec reads the keys for
# the matching codestream, run reads the key and the reason.

# Reasons used more than once.
_te_build="excluded from %check: fails in the build environment"
_te_15="excluded from %check on 15.x"
_te_16="excluded from %check on 16.x"
_te_16_newer="excluded from %check on 16.0 and newer"
_te_fails_72="fails on 7.2, excluded from %check"
_te_flaky_73="flaky on 7.3, excluded from %check"

# Excluded on every codestream.
declare -A TEST_EXCLUDE_COMMON=(
    ["conn-unreach.t"]="$_te_build"
    ["io-wq-unused-exit.t"]="$_te_build"
    ["read-before-exit.t"]="$_te_fails_72"
    ["read-inc-buf-more.t"]="$_te_fails_72"
)

# Excluded on 16.0 and newer, in addition to the common ones.
declare -A TEST_EXCLUDE_COMMON_16=(
    ["connect.t"]="flaky on 16.1 and 7.3, excluded from %check"
    ["io-wq-exit.t"]="$_te_16_newer"
    ["iowait.t"]="$_te_16_newer"
    ["read-mshot.t"]="$_te_16_newer"
    ["sqpoll-exec.t"]="$_te_flaky_73"
    ["thread-exit.t"]="$_te_flaky_73"
)

# _te_add DST SRC: copy all entries of the list SRC into the list DST.
_te_add() {
    local -n _te_dst=$1 _te_src=$2
    local _te_t
    for _te_t in "${!_te_src[@]}"; do
        _te_dst[$_te_t]=${_te_src[$_te_t]}
    done
}

declare -A TEST_EXCLUDE_15
_te_add TEST_EXCLUDE_15 TEST_EXCLUDE_COMMON
TEST_EXCLUDE_15+=(
    ["accept-non-empty.t"]="$_te_15"
    ["accept.t"]="$_te_15"
    ["bind-listen.t"]="$_te_15"
    ["cancel-fd-userdata.t"]="$_te_15"
    ["eploop.t"]="$_te_15"
    ["eventfd-ring.t"]="$_te_15"
    ["evloop.t"]="$_te_15"
    ["fallocate.t"]="$_te_15"
    ["fd-pass.t"]="$_te_15"
    ["fifo-futex-poll.t"]="$_te_15"
    ["file-alloc-range-hint.t"]="$_te_15"
    ["fixed-buf-merge.t"]="$_te_15"
    ["fixed-seg.t"]="$_te_15"
    ["fpos.t"]="$_te_15"
    ["link-timeout.t"]="$_te_15"
    ["min-timeout.t"]="$_te_15"
    ["min-timeout-wait.t"]="$_te_15"
    ["nop.t"]="$_te_15"
    ["poll-mshot-wake.t"]="$_te_15"
    ["recv-bundle-buf-len.t"]="$_te_15"
    ["recv-msgall-stream.t"]="$_te_15"
    ["recv-mshot-fair.t"]="$_te_15"
    ["recvsend_bundle.t"]="$_te_15"
    ["register-restrictions.t"]="$_te_15"
    ["rsrc_tags.t"]="$_te_15"
    ["send_recv.t"]="$_te_15"
    ["sendzc-bug.t"]="$_te_15"
    ["socket-rw-offset.t"]="$_te_15"
    ["sqwait.t"]="$_te_15"
    ["sync-cancel.t"]="$_te_15"
    ["timeout.t"]="$_te_15"
    ["wq-aff.t"]="$_te_15"
)

declare -A TEST_EXCLUDE_16
_te_add TEST_EXCLUDE_16 TEST_EXCLUDE_COMMON
_te_add TEST_EXCLUDE_16 TEST_EXCLUDE_COMMON_16
TEST_EXCLUDE_16+=(
    ["cancel-fd-userdata.t"]="$_te_16"
    ["file-alloc-range-hint.t"]="$_te_16"
    ["min-timeout.t"]="$_te_16"
    ["min-timeout-wait.t"]="$_te_16"
    ["nop-fixed-file-leak.t"]="$_te_16"
    ["poll-mshot-wake.t"]="$_te_16"
    ["recv-bundle-buf-len.t"]="$_te_16"
)

declare -A TEST_EXCLUDE_TW
_te_add TEST_EXCLUDE_TW TEST_EXCLUDE_COMMON
_te_add TEST_EXCLUDE_TW TEST_EXCLUDE_COMMON_16

unset -f _te_add
unset _te_build _te_15 _te_16 _te_16_newer _te_fails_72 _te_flaky_73

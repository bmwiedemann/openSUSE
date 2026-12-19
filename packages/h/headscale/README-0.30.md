**Minimum supported Tailscale client version: v1.86.0**

0.30 is a large release.

- Headscale now serves the Tailscale API. The Terraform provider and the Kubernetes operator work with Headscale unchanged.
- OAuth clients give tools a limited token, and join nodes from containers, `tsnet` and the Tailscale GitHub Action.
- `tailscale cert` and HTTPS with `tailscale serve` work.
- An administrator can approve new devices and start client updates.

It also has many breaking changes: the command line is new, the configuration is strict and typed, and the old API goes away in 0.33. Read the upgrade checklist first, then the sections that apply to you.

### Upgrade checklist

**Before you upgrade**

- Upgrade to the latest 0.29.x. Headscale 0.30 upgrades only from 0.29.x.
- Back up the database. The migration cannot be reversed.
- Update every Tailscale client to v1.86.0 or newer.
- Download the 0.30 binary next to the installed one and run `./headscale check all /etc/headscale/config.yaml`. Do this before you replace the 0.29 server: the check needs no server and no database, and it writes nothing. An unknown key, a removed key or a wrong value now stops the server.
- Read the [new and changed defaults](#new-and-changed-configuration-defaults). An option you did not set now has a value.
- If `prefixes` is outside `100.64.0.0/10` or `fd7a:115c:a1e0::/48`, give the nodes new addresses. Headscale 0.30 does not start while a node holds an address outside these ranges.
- If you ever changed `prefixes` in the config after nodes had registered, run `headscale nodes backfillips` once on 0.29. The command is removed in 0.30. A family that only the new `prefixes` defaults of 0.30 add cannot be filled on 0.29: after the upgrade, `POST /api/v1/node/backfillips` adds it to existing nodes.

**After you upgrade**

- Change container healthchecks from `headscale health` to `headscale debug health`.
- Add `--force` to scripts that delete keys, reject auth requests, or tag user-owned nodes. These commands now ask for confirmation.
- Change every script that reads `-o json`. Some keys have new names, see "JSON output" below.
- Keep the CLI and the server on the same major and minor version. The CLI now refuses to talk to a server of another major or minor version.
- Do not parse the table. It is cut and formatted for people.
- Load the shell completion again (`headscale completion <shell>`): a script saved from 0.29 does not complete the new commands.
- Move every client of `/api/v1` and of gRPC to the new API. gRPC is removed now, and `/api/v1` in 0.33.
- Use every API key and auth key that you still need one time before 0.32, or make it again. See [Credentials](#api-key-and-auth-key-changes).

### New command line

The `headscale` command line is new. A command now takes its target as an argument, and you can use the name of a node or a user in place of its ID. Every list can be filtered, sorted and cut to the columns you want, and every object has a `get` command. `--output json` prints the objects of the new Headscale API.

The old command names and flags are removed. There is no deprecation period. Update your scripts before you upgrade.

The full reference is generated from the code: [Command line reference](https://headscale.net/stable/ref/cli/), and `man headscale`. The new API and the end of `/api/v1` have [their own entry](#apiv1-is-deprecated-and-removed-in-033) in this release.

[#3743](https://github.com/juanfont/headscale/pull/3743) [#3834](https://github.com/juanfont/headscale/pull/3834)

<details>
<summary>Renamed and moved commands</summary>

| Before                                                                     | After                                                                     |
| -------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `headscale configtest`                                                     | `headscale check all`                                                     |
| `headscale policy check -f p.hujson`                                       | `headscale check policy p.hujson`                                         |
| `headscale dumpConfig`                                                     | `headscale generate config --running`                                     |
| `headscale health`                                                         | `headscale debug health`                                                  |
| `headscale mockoidc`                                                       | `headscale debug mockoidc`                                                |
| `headscale debug create-node --name fake-1 -u alice -k <id> -r 10.0.0.0/8` | `headscale debug create-node --name fake-1 --key <id> --route 10.0.0.0/8` |
| `headscale nodes list -u alice`                                            | `headscale nodes list --filter owner=alice`                               |
| `headscale nodes list-routes`                                              | `headscale nodes routes list`                                             |
| `headscale nodes list-routes -i 12`                                        | `headscale nodes routes list 12`                                          |
| `headscale nodes approve-routes -i 12 -r 10.0.0.0/8`                       | `headscale nodes routes set 12 10.0.0.0/8`                                |
| `headscale nodes approve-routes -i 12 -r ""`                               | `headscale nodes routes clear 12`                                         |
| `headscale nodes tag -i 13 -t tag:a,tag:b`                                 | `headscale nodes tags set 13 tag:a,tag:b`                                 |
| `headscale nodes rename -i 12 web-1`                                       | `headscale nodes set 12 --name web-1`                                     |
| `headscale nodes expire -i 12`                                             | `headscale nodes expire 12`                                               |
| `headscale nodes expire -i 12 -e 2027-01-01T00:00:00Z`                     | `headscale nodes set 12 --expiry 2027-01-01`                              |
| `headscale nodes expire -i 12 --disable`                                   | `headscale nodes set 12 --expiry never`                                   |
| `headscale nodes delete -i 12`                                             | `headscale nodes delete 12`                                               |
| `headscale nodes register --user alice --key <id>`                         | `headscale auth register <id> alice`                                      |
| `headscale nodes backfillips`                                              | removed                                                                   |
| `headscale users list -n alice`                                            | `headscale users get alice`                                               |
| `headscale users list -e carol@example.com`                                | `headscale users list --filter email=carol@example.com`                   |
| `headscale users rename -n alice -r alice2`                                | `headscale users set alice --name alice2`                                 |
| `headscale users destroy -n alice`                                         | `headscale users delete alice`                                            |
| `headscale preauthkeys list`                                               | `headscale auth keys list`                                                |
| `headscale preauthkeys create -u 3 --reusable -e 24h`                      | `headscale auth keys create alice --reusable -e 24h`                      |
| `headscale preauthkeys create --tags tag:ci`                               | `headscale auth keys create tag:ci`                                       |
| `headscale preauthkeys expire -i 7`                                        | `headscale auth keys delete 7`                                            |
| `headscale preauthkeys delete -i 7`                                        | `headscale auth keys delete 7`                                            |
| `headscale apikeys list`                                                   | `headscale api keys list`                                                 |
| `headscale apikeys create -e 90d`                                          | `headscale api keys create -e 90d`                                        |
| `headscale apikeys expire -p f0e1d2c3b4a5`                                 | `headscale api keys delete f0e1d2c3b4a5`                                  |
| `headscale apikeys delete -p f0e1d2c3b4a5`                                 | `headscale api keys delete f0e1d2c3b4a5`                                  |
| `headscale auth register --auth-id <id> --user alice`                      | `headscale auth register <id> alice`                                      |
| `headscale auth approve --auth-id <id>`                                    | `headscale auth approve <id>`                                             |
| `headscale auth reject --auth-id <id>`                                     | `headscale auth reject <id>`                                              |
| `headscale policy set -f p.hujson`                                         | `headscale policy set p.hujson`                                           |

New commands: `headscale policy reload`, `headscale api whoami`, `headscale check all`, `headscale check derp-map`, `headscale check extra-records`, `headscale generate config`, `headscale generate nixos-options`, `headscale generate cli-reference`, `headscale generate man`, and `get` on every entity.

`debug create-node` takes no user and has no `--output`: it makes a registration that waits, which `auth register` answers with a user, and prints one sentence.

</details>

<details>
<summary>Positional targets</summary>

`--identifier`, `--id`, `--name`, `--prefix` and `--auth-id` are gone. The target comes after the command.

A node is named by ID, tailnet IP, name or hostname. A user by ID, email, username or OIDC identifier. A key by ID or prefix.

```console
# before
$ headscale nodes delete --identifier 12
$ headscale users destroy --name alice
$ headscale preauthkeys create --user 3            # a user ID only
$ headscale apikeys expire --prefix f0e1d2c3b4a5

# after
$ headscale nodes delete 12
$ headscale nodes delete mynode
$ headscale nodes delete 100.64.0.1
$ headscale users delete alice
$ headscale auth keys create alice
$ headscale api keys delete f0e1d2c3b4a5
```

A name that matches more than one entity is an error that lists the candidates.

</details>

<details>
<summary>Positional files</summary>

`--file` / `-f` is gone. `-` reads from stdin.

```console
# before
$ headscale policy set -f policy.hujson
$ headscale policy check -f policy.hujson

# after
$ headscale policy set policy.hujson
$ headscale check policy policy.hujson
$ generate-policy.sh | headscale policy set -
```

</details>

<details>
<summary>Flags</summary>

Short flags keep one meaning each. Only these exist: `-o`, `-c`, `-h`, `-e` (expiry), `-d` (description), `-u` (user). All others are long only, also on the `debug` test tools.

`--expiration` is now `--expiry` everywhere.

`--force` exists only on commands that can prompt. On any other command it is an unknown flag.

```console
# before
$ headscale users create dave -d "Dave D" -e dave@example.com -p https://x/y.png
$ headscale preauthkeys create -u 3 --expiration 24h
$ headscale nodes list --force                      # accepted, no effect

# after
$ headscale users create dave --display-name "Dave D" --email dave@example.com --picture-url https://x/y.png
$ headscale auth keys create alice --expiry 24h
$ headscale nodes list --force                      # Error
```

</details>

<details>
<summary>Flag syntax</summary>

A flag may be given once. Only `--filter` may be repeated. A list is one value, separated by commas.

A bool flag takes `--force`, `--force=true` or `--force=false`. After `=`, only `true` and `false` are accepted.

Only `-c`, `-o` and `-h` may stand before the subcommand. Every other flag comes after the name of its command.

`-o json` and `-o=json` are promised. `-ojson` and grouped short flags are not.

```console
# before
$ headscale nodes list -o yaml -o json             # the last one won
$ headscale preauthkeys create --tags tag:a --tags tag:b
$ headscale nodes delete -i 12 --force=1
$ headscale --force nodes delete -i 12

# after
$ headscale nodes list -o json
$ headscale nodes delete 12 --force --force         # Error
$ headscale auth keys create tag:a,tag:b
$ headscale nodes delete 12 --force=true
$ headscale nodes delete 12 --force=1               # Error
$ headscale --force nodes delete 12                 # Error
$ headscale -c /etc/headscale/config.yaml nodes list
```

</details>

<details>
<summary>Help and completion</summary>

There is no `help` command. Use `--help` or `-h`.

Tab offers an alias when no command name fits what is typed. It offers files only for a file argument or a path flag such as `--config`, and after a mistake on the line only when the word is in such a slot that Tab understood.

`headscale --version` is new. It prints the version line only, and it does not check for updates. `headscale version` stays.

`man headscale` is new. The one page has every command.

```console
# before
$ headscale help nodes
$ headscale nodes lo<Tab>                           # nothing: aliases were never offered
$ headscale nodes rename -i 12 <Tab>                # file names
$ headscale nodez <Tab>                             # file names

# after
$ headscale nodes --help
$ headscale help nodes                              # Error
$ headscale nodes routes ap<Tab>                    # approve
$ headscale nodes set mynode --name <Tab>           # nothing
$ headscale nodez <Tab>                             # the commands of headscale

# new
$ headscale --version
$ man headscale
```

</details>

<details>
<summary>Removed aliases</summary>

Only `ls` (list), `rm` (delete) and `nodes routes approve` (routes set) remain.

```console
# before
$ headscale node ls
$ headscale user new dave
$ headscale nodes show
$ headscale preauthkeys c -u 3
$ headscale nodes del -i 12
$ headscale gen private-key

# after
$ headscale nodes ls
$ headscale users create dave
$ headscale nodes list
$ headscale auth keys create alice
$ headscale nodes rm 12
$ headscale generate private-key
```

</details>

<details>
<summary>JSON output</summary>

`-o json` prints the objects of the new Headscale API (`/api/headscale/v0`). The keys are camelCase, every ID is a string, and every time is RFC 3339.

`yaml` and `json-line` are removed. An unknown format is an error.

```console
# before (0.29)
$ headscale nodes list -o json | jq '.[0]'
{"id": 12, "name": "ubuntu-vm", "given_name": "mynode",
 "user": {"id": 3, "name": "alice"}, "ip_addresses": [...],
 "online": true, "last_seen": {"seconds": ...}, ...}

# after
$ headscale nodes list -o json | jq '.[0]'
{"id": "12", "name": "mynode", "hostname": "ubuntu-vm",
 "owner": {"user": {"id": "3", "name": "alice", ...}, "tags": []},
 "addresses": [...], "connectedToControl": true, "lastSeen": "2026-11-10T09:14:00Z", ...}
```

Node keys, before and after. Note that `name` changes its meaning:

| Before (0.29)      | After                                                               |
| ------------------ | ------------------------------------------------------------------- |
| `id` (a number)    | `id` (a string)                                                     |
| `given_name`       | `name`                                                              |
| `name`             | `hostname`                                                          |
| `user`             | `owner.user`                                                        |
| `tags`             | `owner.tags`                                                        |
| `ip_addresses`     | `addresses`                                                         |
| `online`           | `connectedToControl`                                                |
| `last_seen`        | `lastSeen`                                                          |
| `expiry`           | `expiry`; `null` when the node never expires                        |
| `approved_routes`  | `enabledRoutes`                                                     |
| `available_routes` | `advertisedRoutes`                                                  |
| `subnet_routes`    | `servingRoutes`                                                     |
| `register_method`  | `registerMethod`                                                    |
| `pre_auth_key`     | `authKeyId` (the ID only)                                           |
| `machine_key`      | `machineKey`                                                        |
| `node_key`         | `nodeKey`                                                           |
| `disco_key`        | `discoKey`                                                          |
| `created_at`       | `created`                                                           |
| not there          | `fqdn`, `expired`, `clientVersion`, `os`, `ephemeral`, `attributes` |

Users, auth keys, API keys and OAuth clients change in the same way. `headscale <group> list --list-columns` prints the field of every column, and the API reference describes every object.

With `-o json`, a command that changes something prints the object after the change. `delete` prints nothing, with two exceptions: `users delete` prints what it removed, and the delete of a credential prints the revoked record.

`version -o json` is not an API object. Its keys are now Go field names: `buildTime` is `BuildTime`, `version` is `Version`.

`-o json` no longer silences log lines and no longer changes the update check. Server commands print no log lines in any mode.

`check`, `generate`, `serve` and `completion` have no `-o`. `generate private-key -o json` printed `{"private_key": …}`; now `generate private-key` prints the key alone.

```console
# before
$ headscale nodes list -o yaml
$ headscale generate private-key -o json

# after
$ headscale nodes list -o json
$ headscale nodes list -o yaml                       # Error: "yaml" is not a valid --output: the only format is json.
$ headscale nodes list --columns id,name -o json     # Error: --columns works on tables only.
$ headscale generate private-key
```

</details>

<details>
<summary>Filters, sorting and columns</summary>

The filter flags of single commands are replaced by `--filter` on every list. `=` is exact, `:` is contains, `<` and `>` compare times, numbers and versions. The filter also applies to `-o json`.

```console
# before
$ headscale nodes list --user alice
$ headscale users list --email carol@example.com
$ headscale users list --identifier 3

# after
$ headscale nodes list --filter owner=alice
$ headscale users list --filter email=carol@example.com
$ headscale users get 3

# new
$ headscale nodes list --filter 'last-seen>30d'
$ headscale nodes list --columns +os,+hostname --sort -last-seen
$ headscale nodes list --list-columns
$ headscale auth keys list --filter owner=tag:ci
```

</details>

<details>
<summary>Tables</summary>

The default node columns are `ID`, `NAME`, `OWNER`, `IP`, `VERSION`, `ONLINE`, `LAST SEEN`, `EXPIRY`.

`Hostname`, `MachineKey`, `NodeKey` and `Ephemeral` are no longer shown by default. `User` and `Tags` are merged into `OWNER`. `Expired` is merged into `EXPIRY`. `Connected` is now `ONLINE`.

IP addresses are on one line. Times are relative. In a pipe the table has no colour and one line per row.

`get`, messages and errors add the date and time in your time zone: `in 3d (2026-12-12 15:34 IST)`. Set `TZ=UTC` to see UTC. A date in a flag or a filter, such as `--expiry 2026-12-10`, is midnight in your time zone. `-o json` stays in UTC.

```
# before
ID | Hostname | Name | MachineKey | NodeKey | User | Tags | IP addresses | Ephemeral | Last seen | Expiration | Connected | Expired

# after
ID  NAME     OWNER   IP                    VERSION  ONLINE  LAST SEEN  EXPIRY
12  mynode   alice   100.64.0.1, fd7a::1   1.82.0   yes     now        in 89d

# to get a column back
$ headscale nodes list --columns +hostname,+node-key
```

Other tables change too:

| Table     | Before                                                                  | After                                                     |
| --------- | ----------------------------------------------------------------------- | --------------------------------------------------------- |
| users     | `ID, Name, Username, Email, Created`                                    | `ID, NAME, DISPLAY NAME, EMAIL, PROVIDER, COUNT, NODES`   |
| auth keys | `ID, Key/Prefix, Reusable, Ephemeral, Used, Expiration, Created, Owner` | `ID, PREFIX, OWNER, REUSABLE, EPHEMERAL, EXPIRY, CREATED` |
| API keys  | `ID, Prefix, Expiration, Created`                                       | `ID, PREFIX, OWNER, EXPIRY, CREATED, LAST SEEN`           |
| routes    | `ID, Hostname, Approved, Available, Serving (Primary)`                  | `ID, NAME, ENABLED, ADVERTISED, SERVING`                  |

In the users table, `NAME` is now the username. Before, `Name` was the display name and `Username` the username.

</details>

<details>
<summary>Errors and exit codes</summary>

Errors are plain text on stderr in every output mode. They are no longer a JSON object.

A declined prompt exits 1. A prompt without a terminal is an error.

```console
# before
$ headscale nodes list -o json            # server down
{"error": "connecting to ..."}

$ echo n | headscale nodes delete -i 12; echo $?
0

# after
$ headscale nodes list -o json            # server down
Error: cannot connect to /var/run/headscale/headscale.sock: no such file or directory      (stderr, exit 1)

$ echo n | headscale nodes delete 12; echo $?
Error: confirmation needed, but there is no terminal.
Run again with --force to delete Node 12 (mynode).
1
```

</details>

<details>
<summary>Version check</summary>

The CLI compares its version with the server's. When the major or minor version differs, the command stops.

```console
# after
$ headscale nodes list
Error: this headscale is 0.31.2 (3f2a9c1), the server is 0.30.4 (a491228).
The CLI and the server must have the same major and minor version.
If you just upgraded, restart the server.
```

</details>

<details>
<summary>Confirmation prompts</summary>

New prompts: `auth keys delete`, `api keys delete`, `auth reject`, and `nodes tags set` on a node that a user owns.

```console
# before
$ headscale preauthkeys expire -i 7            # no question

# after
$ headscale auth keys delete 7                 # asks
$ headscale auth keys delete 7 --force         # does not ask
```

</details>

<details>
<summary>Argument errors</summary>

Extra arguments were silently ignored. Now every command checks its arguments. An empty list value is an error too.

```console
# before
$ headscale nodes approve-routes -i 2 "0.0.0.0/0"
Node updated                                  # nothing was approved

# after
$ headscale nodes routes set 2
Error: `nodes routes set` needs 2 arguments, got 1.

$ headscale nodes routes set 2 ""
Error: the route list is empty.
```

</details>

<details>
<summary>Keys</summary>

The owner of an auth key is one positional argument: a user, or a list of tags. A key cannot have both.

Lists show only keys that work. `--all` shows used, expired and revoked keys. This is new for API keys too: an expired API key is hidden by default.

**A key ends with `delete`, and `delete` no longer removes the record at once.** The key stops working at once and shows as `revoked`. The server removes the record after the retention time, 7 days by default. This is the same for auth keys, API keys and OAuth clients, and it is what the Tailscale API does. `expire` and `revoke` are gone as separate commands.

An auth key for tags needs tags that the policy names. A key for an unknown tag is refused.

On create, stdout carries only the key. The notes go to stderr.

```console
# before
$ headscale preauthkeys create --user 3 --tags tag:ci        # tagged key, "created by" user 3
$ headscale preauthkeys list                                 # all keys
$ headscale apikeys list                                     # all keys

# after
$ headscale auth keys create tag:ci
$ headscale auth keys list                                   # usable keys
$ headscale auth keys list --all                             # all keys, with STATE
$ headscale api keys list --all

$ headscale auth keys delete 7                               # revoked now, removed after credentials.revoked_retention

# new
$ headscale auth keys create tag:ci -d "CI runners"          # a description
$ headscale api keys create --user alice                     # an API key owned by a user
$ headscale auth keys get ab12cd345678
```

</details>

<details>
<summary>Nodes</summary>

`rename` and the expiry flags are now `nodes set`. A time in the past is rejected. An empty name resets the name to the one made from the hostname. Name and expiry change together, or not at all.

`nodes routes list` with an unknown node is an error. It used to list every node.

`exit` in a route list means both exit routes.

`nodes update-client` says why a node did not start the update.

```console
# before
$ headscale nodes rename -i 12 web-1
$ headscale nodes expire -i 12 -e 2020-01-01T00:00:00Z       # accepted: node expired

# after
$ headscale nodes set 12 --name web-1
$ headscale nodes set 12 --name ""                           # the name made from the hostname
$ headscale nodes set 12 --expiry 2020-01-01                 # Error: ... is in the past.
$ headscale nodes expire 12

# new
$ headscale nodes get mynode
$ headscale nodes set mynode --expiry 90d
$ headscale nodes routes set gateway 10.0.0.0/8,exit
$ headscale nodes tags list
$ headscale nodes list --columns +public-ip
```

</details>

<details>
<summary>Users</summary>

`users set` changes the username, display name, email and picture of a local user. `users rename` is gone.

`users delete` also removes the user's API keys. `users delete --with-nodes` removes the nodes too. When the user's nodes or keys are not the ones the prompt showed, nothing is removed, and the CLI asks again.

`users create` checks its input: the picture URL must be an absolute `http` or `https` URL, and the email must be an address.

```console
# before
$ headscale users rename --name alice --new-name alice2
$ headscale users create dave --picture-url "javascript:alert(1)"    # accepted

# after
$ headscale users set alice --name alice2
$ headscale users create dave --picture-url "javascript:alert(1)"    # Error

# new
$ headscale users set alice --display-name "Alice A" --email a@b.c
$ headscale users set alice --picture-url ""                 # clear
$ headscale users get alice
$ headscale users delete alice --with-nodes
```

</details>

<details>
<summary>Auth requests</summary>

`auth approve` is for an SSH check. `auth register` is for a registration. The wrong one is now an error. Before, `auth approve` on a registration was accepted and the node had to start again.

The prompt of `auth reject` and the messages of all three say what is being answered.

A request that was answered already is an error, whoever answered it: `no auth request has this ID. It may have timed out, or it was answered already.` The auth ID may be given as the whole URL that the node shows; only the ID in it is used.

```console
# after
$ headscale auth approve <registration-auth-id>
Error: this is a registration request. It needs a user:
  headscale auth register <auth-id> <user>
```

</details>

<details>
<summary>Policy and configuration</summary>

`check config` and `check policy` need no server and no database, and they write nothing. `check policy` runs the tests in the policy.

A check prints one line when it passes. What the configuration warns about goes to stderr as `warning: …`, whatever `log.level` and `log.format` say. `-` reads stdin, as HuJSON when it starts with `{` or `[` and as YAML otherwise. A check reads at most 16 MiB of a file or of stdin; a larger one is an error.

`check config <file>` and `check all <file>` do not look at `--config` or `HEADSCALE_CONFIG`, so a new file can be checked before it is put in place.

To test a policy against the users and nodes of a running server, use `policy set --dry-run`.

`policy reload` asks the server to read the policy again and prints the result.

The bypass flag has a new name: `--bypass-grpc-and-access-database-directly` is now `--bypass-server-and-access-database-directly`. `policy check` with the bypass is now `policy set --dry-run` with the bypass. The bypass refuses while a server runs, no longer migrates the database, and refuses a database of another version; the old CLI migrated it. In file mode it reads the policy file and refuses `set`, where the old CLI read and wrote the row.

`policy get -o json` prints the API's policy object. `policy get` with no policy exits 0 with a note on stderr. A refused policy is told at the line and column of each problem. The aliases `show`, `view`, `fetch`, `put` and `update` are gone.

`generate config --running` prints the configuration of the running server, as the server gives it: the `cli` section left out, and each secret written as `<redacted>`. It asks the server, so a token needs `all`: the answer names internal hosts, paths and accounts. A configuration whose secret is `<redacted>` is a config error: `check config` fails on it, and `serve` exits 78 and is not restarted by the systemd units.

`serve` exits 78 when it loaded a configuration file and the configuration is wrong, in the file or in a `HEADSCALE_*` variable, and 1 for every other failure. `serve -c` with a file that does not exist answers `Error: the config file nope.yaml does not exist.`

`generate private-key` reads no config: a broken config no longer makes it fail.

```console
# before
$ headscale configtest                          # opened the database, ran migrations
$ headscale policy check -f p.hujson            # needed a running server
$ headscale policy check -f p.hujson --bypass-grpc-and-access-database-directly
$ headscale dumpConfig                          # wrote /etc/headscale/config.dump.yaml

# after
$ headscale check config
$ headscale check config new.yaml               # HEADSCALE_CONFIG is not looked at
$ headscale check policy p.hujson
$ headscale check all
$ generate-config.sh | headscale check config -
$ headscale policy set p.hujson --dry-run
$ headscale policy set p.hujson --dry-run --bypass-server-and-access-database-directly
$ headscale policy reload
$ headscale generate config --running
```

</details>

<details>
<summary>Health and warnings</summary>

`headscale health` is now `headscale debug health`. It prints `healthy`; before it printed an empty line.

The login page and the SSH-check page print `headscale auth register <auth-id> USERNAME` and `headscale auth approve <auth-id>`, and the hints for a node whose name or expiry cannot be sent print `headscale nodes set <id> --name <name>` and `headscale nodes expire <id>`.

Only `headscale version` and the start of `headscale serve` ask GitHub for a newer release. Other commands no longer do. This removes the long wait on hosts without outbound access.

Server commands no longer print `WRN no config file found, using defaults`.

```console
# before
$ time headscale users list               # no outbound access
real 0m30.1s

# after
$ time headscale users list
real 0m0.1s
```

</details>

### `/api/v1` is deprecated, and removed in 0.33

Headscale's own API is now `/api/headscale/v0`. The CLI uses it. The legacy API at `/api/v1` keeps working in 0.30, 0.31 and 0.32, but it is frozen: it gets fixes only. Headscale 0.33 removes it. Its OpenAPI document, its answers and the server's log say so to its clients. The guide below takes each call to its v0 form.

The gRPC API, Protobuf and grpc-gateway are removed. `/api/v1` now has an OpenAPI 3.1 document at `/api/v1/openapi.yaml` and docs at `/api/v1/docs`. They replace the Swagger 2.0 document and the `/swagger` UI.

A Go program calls v0 through the package `github.com/juanfont/headscale/client`, as the CLI does. `client.New` sets up the version check, the timeouts and the unix socket of a local server.

[#3324](https://github.com/juanfont/headscale/pull/3324) [#3743](https://github.com/juanfont/headscale/pull/3743)

<details>

<summary>Migrate from /api/v1</summary>

How a client of `/api/v1` learns it:

- Its OpenAPI document, at `/api/v1/openapi.yaml`, marks every operation `deprecated`; a client generated from it
  shows the mark.
- Every answer to a path under `/api/v1`, an error or a `404` too, carries `Deprecation`
  ([RFC 9745](https://www.rfc-editor.org/rfc/rfc9745)) and a `Link` to this entry. It carries no `Sunset`
  ([RFC 8594](https://www.rfc-editor.org/rfc/rfc8594)) until 0.33 has a date. A web UI that calls it cross-origin from the browser
  reads them only when its reverse proxy exposes them; Headscale sends no CORS headers for `/api/v1`.
- The server logs one warning the first time a client calls an operation of `/api/v1` after each start, with the
  operation and the client's address.

#### What changes for every client

- **Every list is paged.** Every `GET` of a collection (`/nodes`, `/users`, `/auth-keys`, `/api-keys`,
  `/oauth-clients`, `/tags`) answers one page. Follow `nextPageToken`, sent back as `pageToken`, until it is missing.
- **IDs, not names.** Every path, body and filter names a user by its ID (the `user` filters, `userId`); find the ID
  with `GET /users?name=`.
- **`name` of a node changes meaning.** In `/api/v1` `name` is the hostname and `givenName` the name; in v0 `name` is
  the name and `hostname` the hostname. Code that reads `name` still runs and shows the other value.
- **Status codes.** `/api/v1` answered `200` to every success. In v0 a `POST` that makes something answers `201`:
  `/users`, `/auth-keys`, `/api-keys`, `/oauth-clients`, `/auth-requests/{id}/register` (the node) and `/debug/nodes`
  (the auth request). `DELETE` of a node, an auth key, an API key or an OAuth client, and `approve` and `reject` of an
  auth request, answer `204` with no body. `DELETE /users/{id}` answers `200` with what was removed, or with
  `dryRun=true` what would be. Every other success is `200` with a body.
- **Errors.** Every error, a path no operation has too, is a problem (`application/problem+json`): the text is
  `detail`, and `code` is a string such as `name_taken`, listed under [problem codes](https://headscale.net/stable/ref/api/problems/).
- **Values.** Enums are short words (`cli`, not `REGISTER_METHOD_CLI`); a time that is not set is `null`, never the
  year 1.
- **Keys need an expiry.** A new auth key or API key without `expiry` is refused with `expiry_required`. An OAuth
  client has no expiry.
- **Owner.** A node and an auth key have `owner`: one user, or tags (then `user` is `null`). A tagged auth key is made
  with `tags` and no `userId`. An API key's `owner` is the user recorded on it, or `null`; its `tags` is always `[]`,
  and the owner does not limit what the key may do.
- **A delete of a key revokes it.** `DELETE` of an auth key, an API key or an OAuth client refuses the credential at
  once, and the record stays readable with `state` `revoked`. Read `removal` for when the server removes it: a time,
  or `null` when it is kept for ever (`credentials.revoked_retention` is zero or less, or a node still refers to the
  auth key). `/api/v1` removed the record of a deleted key at once.
- **CORS.** v0 answers CORS itself for the origins in `api.cors.allowed_origins`. A reverse proxy that answers CORS in
  its place must allow `PATCH` and `PUT`.

#### Each call

Paths are relative to `/api/v1` and `/api/headscale/v0`.

| `/api/v1`                              | API v0                                         | What changes                                                                                    |
| -------------------------------------- | ---------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `GET /node`                            | `GET /nodes`                                   | paged; `user` filter takes an ID; an unknown user gives `{"nodes": []}`, not `404`              |
| `GET /node/{nodeId}`                   | `GET /nodes/{id}`                              | the same object as in the list                                                                  |
| `DELETE /node/{nodeId}`                | `DELETE /nodes/{id}`                           | `204`                                                                                           |
| `POST /node/{nodeId}/expire`           | `POST /nodes/{id}/expire`, `PATCH /nodes/{id}` | now is the action, or `"expiry": "now"`; a future time, or `null` for never, is `expiry`        |
| `POST /node/{nodeId}/rename/{newName}` | `PATCH /nodes/{id}`                            | the name is in the body, as `name`                                                              |
| `POST /node/{nodeId}/tags`             | `PUT /nodes/{id}/tags`                         |                                                                                                 |
| `POST /node/{nodeId}/approve_routes`   | `PUT /nodes/{id}/routes`                       |                                                                                                 |
| `POST /node/register`                  | `POST /auth-requests/{id}/register`            | takes a user ID; `201` with the node                                                            |
| `POST /node/backfillips`               | none                                           | works until 0.33 removes `/api/v1`                                                              |
| `POST /debug/node`                     | `POST /debug/nodes`                            | takes no user; `201` with the auth request it made, not a node                                  |
| `GET /user`                            | `GET /users`, `GET /users/{id}`                | paged; filters combine; a get by ID exists                                                      |
| `POST /user`                           | `POST /users`                                  | `201`; `name` is required                                                                       |
| `POST /user/{oldId}/rename/{newName}`  | `PATCH /users/{id}`                            | also display name, email and picture                                                            |
| `DELETE /user/{id}`                    | `DELETE /users/{id}`                           | `withNodes`, `dryRun` and `expect`; `200` with what was removed, not `204`                      |
| `GET /preauthkey`                      | `GET /auth-keys`, `GET /auth-keys/{id}`        | paged; revoked keys are listed until removed; `state`; plain `prefix`                           |
| `POST /preauthkey`                     | `POST /auth-keys`                              | `userId` or `tags`; `expiry` required; `description`                                            |
| `POST /preauthkey/expire`              | `DELETE /auth-keys/{id}`                       | the ID is in the path; revokes at once; the state is `revoked`, not `expired`                   |
| `DELETE /preauthkey?id=`               | `DELETE /auth-keys/{id}`                       | the ID is in the path; revokes at once and keeps the record; see `removal`                      |
| `GET /apikey`                          | `GET /api-keys`, `GET /api-keys/{id}`          | paged; `owner`, `state`, plain `prefix`                                                         |
| `POST /apikey`                         | `POST /api-keys`                               | answers with the whole key; `userId`; `expiry` required                                         |
| `POST /apikey/expire`                  | `DELETE /api-keys/{id}`                        | by ID only; revokes at once; the state is `revoked`                                             |
| `DELETE /apikey/{prefix}`              | `DELETE /api-keys/{id}`                        | by ID only; revokes at once and keeps the record; see `removal`                                 |
| `POST /auth/register`                  | `POST /auth-requests/{id}/register`            | takes a user ID, not a username                                                                 |
| `POST /auth/approve`                   | `POST /auth-requests/{id}/approve`             | SSH checks only; a registration is `register`ed or `reject`ed (`auth_request_kind`); `204`      |
| `POST /auth/reject`                    | `POST /auth-requests/{id}/reject`              | `204`                                                                                           |
| `GET /policy`                          | `GET /policy`                                  | `mode`, `path` and an `ETag`; `updated`, `null` in file mode; no `500` when no policy is stored |
| `PUT /policy`                          | `PUT /policy`                                  | `If-Match`; `dryRun`; each error has its line and column where it has a place in the text       |
| `POST /policy/check`                   | `PUT /policy?dryRun=true`                      |                                                                                                 |
| none                                   | `GET /config`                                  | new in v0; a token needs `all`, as an API key has                                               |
| `GET /health`                          | `GET /health`                                  | `503` with reasons; `warnings`                                                                  |

#### Examples

**Rename a node**

```console
# before
curl -X POST -H "Authorization: Bearer <API_KEY>" \
    https://headscale.example.com/api/v1/node/12/rename/web-1
# after
curl -X PATCH -H "Authorization: Bearer <API_KEY>" --json '{"name": "web-1"}' \
    https://headscale.example.com/api/headscale/v0/nodes/12
```

**Disable a node's key expiry**

```console
# before
curl -X POST -H "Authorization: Bearer <API_KEY>" \
    "https://headscale.example.com/api/v1/node/12/expire?disableExpiry=true"
# after
curl -X PATCH -H "Authorization: Bearer <API_KEY>" --json '{"expiry": null}' \
    https://headscale.example.com/api/headscale/v0/nodes/12
```

In v0 the call without a body is `POST /nodes/{id}/expire`, which expires it now.

**Create an auth key**

```console
# before
curl -H "Authorization: Bearer <API_KEY>" \
    --json '{"user": "3", "reusable": true, "expiration": "2030-01-01T00:00:00Z"}' \
    https://headscale.example.com/api/v1/preauthkey
# after
curl -H "Authorization: Bearer <API_KEY>" \
    --json '{"userId": "3", "reusable": true, "expiry": "2030-01-01T00:00:00Z"}' \
    https://headscale.example.com/api/headscale/v0/auth-keys
```

</details>

### Tailscale API and OAuth clients

Headscale now serves a subset of the Tailscale API at `/api/v2`. Tools made for Tailscale, such as the Terraform provider and the Kubernetes operator, work with Headscale unchanged. [#3329](https://github.com/juanfont/headscale/pull/3329) [#3333](https://github.com/juanfont/headscale/pull/3333)

The v2 API uses OAuth 2.0 client credentials, as Tailscale does. An OAuth client makes short-lived access tokens. Its scopes limit what a token may do, and its tags limit the devices a token may create. `headscale api oauth-clients` manages the clients. An API key still has full access. [#3334](https://github.com/juanfont/headscale/pull/3334)

An OAuth client secret also joins nodes, as `tskey-client-…?baseURL=<headscale>`. Use it with `tailscale up`, containers, `tsnet` or the Tailscale GitHub Action. Each join creates a tagged key. `--advertise-tags` leaves the assigned tags unchanged when it requests a subset of the key's tags. Other requests replace tags only when the key's tags or user directly own every requested tag. [#3351](https://github.com/juanfont/headscale/pull/3351)

See [the API docs](https://headscale.net/stable/ref/api/).

<details>
<summary>Supported endpoints</summary>

- A device `name` is the MagicDNS FQDN without its trailing dot. The `user` of a tagged device is the creator of its join key, when known. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Devices report `connectedToControl`, `lastSeen` and `blocksIncomingConnections`. `fields=all` adds `sshEnabled`, `distro` and `clientConnectivity`. [#3649](https://github.com/juanfont/headscale/pull/3649)
- `GET /device/{id}/attributes`, scoped `devices:posture_attributes:read`, reports `ip:publicAddress`: the source IP of the node's latest control connection. Behind a reverse proxy, set `trusted_proxies` or it reports the proxy. [#3419](https://github.com/juanfont/headscale/pull/3419)
- Auth key lists hide spent, expired and revoked keys. An OAuth token needs `all=true` to list keys created without tokens. Tags do not limit lists. [#3619](https://github.com/juanfont/headscale/pull/3619)
- An auth key `expirySeconds` must be between 0 and 90 days, as Tailscale does. [#3254](https://github.com/juanfont/headscale/pull/3254)
- A tagged OAuth client issues tokens only for its tags. Its `all` scope still lets a token create an OAuth client with other tags or none, as Tailscale does: give `all` only to a client that may have every tag. [#3619](https://github.com/juanfont/headscale/pull/3619)
- A tag write by an OAuth token needs permission for all current and requested tags, and it replaces the set. Disallowed tags return `400`. [#3619](https://github.com/juanfont/headscale/pull/3619)
- An OAuth client keeps its newest 1,000 tokens. At the limit, a new token invalidates the oldest, even before expiry. Use separate clients for long-lived integrations. [#3619](https://github.com/juanfont/headscale/pull/3619)
- `POST /tailnet/-/acl/validate` checks a policy. Terraform provider 0.29.3 and newer call it at plan time. [#3622](https://github.com/juanfont/headscale/pull/3622)
- `POST /device/{id}/key` turns key expiry on or off and keeps the time. `POST /device/{id}/expire` writes the time only, so a node with key expiry off stays logged in. [#3718](https://github.com/juanfont/headscale/pull/3718)
- A policy write checks `If-Match` before the policy, as Tailscale does. [#3824](https://github.com/juanfont/headscale/pull/3824)
- Settings report `routeSelection`, and `httpsEnabled` from `dns.certificates.enabled`. [#3649](https://github.com/juanfont/headscale/pull/3649) [#3554](https://github.com/juanfont/headscale/pull/3554)
- A request body may be 64 KiB, or 1 MiB for a policy. A body read stops after five seconds. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Errors use Tailscale's text and content types. [#3649](https://github.com/juanfont/headscale/pull/3649)

</details>

### API key and auth key changes

API keys and auth keys made by older releases keep working on 0.30, but support for them ends in 0.32. Use each key you still need one time on 0.30 or 0.31, or make it again. New keys are longer, and Headscale stores only a SHA-256 hash of them.

A credential is accepted only when it starts with its prefix (`hskey-api-`,
`hskey-auth-`, `hskey-oauthtok-`). Text before the prefix, such as a second
space after `Bearer`, is now refused.

Keys created by older releases keep working on 0.30. Support for them is
removed on this schedule:

- **0.31** drops the upgrade from the 0.29 tables: upgrade to 0.30 first, as
  the one-minor-version-at-a-time rule already requires.
- **0.32** drops bcrypt verification. A bcrypt-hashed key is rehashed to SHA-256
  the first time it authenticates, so use every API key and auth key you
  still need at least once on 0.30 or 0.31. Keys not used by then stop working
  and must be reissued.
- **0.32** drops the legacy key formats: API keys of the form `prefix.secret`
  (shown with a 7-character prefix in 0.29's `headscale apikeys list`) and
  auth keys from before 0.28.0 (shown as `hskey-auth-legacy-…` in 0.29's
  `headscale preauthkeys list`). Using them does not help; reissue them before
  upgrading to 0.32.

[#3352](https://github.com/juanfont/headscale/pull/3352)

### Strict configuration

Headscale used to ignore a key it did not know and read a bad value as a default. With a typo, the server quietly did not do what you expected.

Headscale now stops on an unknown or removed key, or on a value that does not fit its key. The error names the key, where it was set and, for a removed key, what replaces it. [#3674](https://github.com/juanfont/headscale/pull/3674) [#3677](https://github.com/juanfont/headscale/pull/3677)

`headscale check` checks a file before you deploy it and says what to fix. It needs no server and no database.

```console
$ headscale check config new.yaml
$ headscale check policy policy.hujson
$ headscale check all
```

`check all` checks the configuration and then every file it names: the policy, DERP maps, extra records, the TLS certificate and key, and private keys. `check policy` also runs the `tests` and `sshTests` of the policy. [#3668](https://github.com/juanfont/headscale/pull/3668) [#3669](https://github.com/juanfont/headscale/pull/3669)

Every option now has a default, so a configuration needs only `server_url`. An option you did not set before now has a value: read the [new and changed defaults](#new-and-changed-configuration-defaults). [#3683](https://github.com/juanfont/headscale/pull/3683)

```yaml
server_url: https://headscale.example.com
```

A secret can have a `file:` prefix. Headscale then reads it from that file. [#3674](https://github.com/juanfont/headscale/pull/3674)

```yaml
oidc:
  client_secret: "file:${CREDENTIALS_DIRECTORY}/oidc_client_secret"
```

The configuration file can also be JSON or HuJSON. [#3674](https://github.com/juanfont/headscale/pull/3674)

`headscale generate config` prints a complete configuration: every option, its default and its documentation. `headscale generate config --running` prints the configuration of the running server in the same format, with secrets redacted. The old `config-example.yaml` is removed. [#3680](https://github.com/juanfont/headscale/pull/3680)

The docs come from the same source, so they are correct for their version:

- [Configuration options](https://headscale.net/stable/ref/configuration-options/) lists every option with its type, default, environment variable and examples.
- [Removed keys](https://headscale.net/stable/ref/configuration-options/#removed-keys) lists what replaced each removed option.
- The options of the NixOS module.

### NixOS module

The NixOS module in this repository now uses the same options as Headscale,
fully typed. A wrong value fails evaluation, and a configuration that works in
the module works in Headscale.

Secrets are kept out of the Nix store. Load them as systemd credentials and
reference them with `file:`:

```nix
imports = [ inputs.headscale.nixosModules.default ];

services.headscale = {
  enable = true;
  settings = {
    server_url = "https://headscale.example.com";
    oidc = {
      issuer = "https://sso.example.com";
      client_id = "headscale";
      client_secret = "file:\${CREDENTIALS_DIRECTORY}/oidc-client-secret";
    };
  };
};
systemd.services.headscale.serviceConfig.LoadCredential = [
  "oidc-client-secret:/run/secrets/oidc-client-secret"
];
```

A configuration or policy that Headscale rejects fails `nixos-rebuild build`,
and a switch stops before it restarts Headscale. This prevents the system from
going into a bad state.

Many options are removed or renamed. The NixOS module section under BREAKING
maps each one to its replacement.

[#3682](https://github.com/juanfont/headscale/pull/3682)

### NixOS test kit

Projects built on Tailscale, such as tsnet services, tailscaled integrations or
Tailscale client implementations, can now test against a real control server
in their NixOS VM tests. Import `nixosModules.testkit` on a node named
`headscale`. Clients join `http://headscale` with no certificates or other
setup, and `hs-authkey OWNER` on that node mints their auth keys, for a user or
for tags.
`nixosModules.testkit-peer` adds a tailscaled peer that joins with `hs-join KEY`:

```nix
nodes.headscale.imports = [ inputs.headscale.nixosModules.testkit ];
nodes.peer.imports = [ inputs.headscale.nixosModules.testkit-peer ];
# testScript: peer.succeed(f"hs-join {headscale.succeed('hs-authkey alice').strip()}")
```

See `nix/README.md` for the full contract, recipes for tsnet and non-Go
clients, and how to run the same setup without Nix.

**BREAKING** for projects that use the kit from the main branch: `hs-authkey` takes an owner, as `headscale auth keys create` does. The owner is a user name or a list of tags. For a user, the script still creates the user when it is missing. A tag must be in the policy, and the kit starts with no policy: set one with `headscale policy set` before you ask for a key for tags. `--expiration` is now `--expiry`.

```console
# before
$ hs-authkey alice
$ hs-authkey alice --tags tag:ci
$ hs-authkey alice --expiration 48h

# after
$ hs-authkey alice
$ hs-authkey tag:ci
$ hs-authkey alice --expiry 48h
```

`hs-authkey` adds `--reusable` and `--expiry 24h` unless the caller sets them. A test script that calls the CLI itself must use the [new command line](#new-command-line): a field that is gone from `-o json`, such as `.online`, now reads `null`.

### TLS certificates for nodes

`tailscale cert` and HTTPS with `tailscale serve` now work. Headscale publishes
the ACME DNS-01 challenge through a built-in DNS provider: `acmedns`,
`cloudflare`, `digitalocean`, `gigahost`, `googleclouddns`, `hetzner`, `ovh`, `porkbun`, `powerdns` or `rfc2136`. `dns.base_domain` must be a public domain you control. [#3554](https://github.com/juanfont/headscale/pull/3554) [#3711](https://github.com/juanfont/headscale/pull/3711) [#3784](https://github.com/juanfont/headscale/pull/3784) [#3807](https://github.com/juanfont/headscale/pull/3807) [#3811](https://github.com/juanfont/headscale/pull/3811)

### Remote client updates

`headscale nodes update-client` and `POST /api/v2/device/{id}/update-client` ask a
connected node to update its Tailscale client, like the "Start update" button of
the Tailscale admin console. `GET /api/v2/device/{id}/update-status` reports the
update. The API answers as Tailscale does: a node that does not allow remote
updates, is not connected, or refuses is "not found"; the CLI says which it is. See [the client docs](https://headscale.net/stable/about/clients/#update-clients). [#3632](https://github.com/juanfont/headscale/pull/3632)

### Device approval

With `node.device_approval: true`, a new device registers and then waits. It
has no access to the tailnet until an administrator approves it. The option is
off by default. Every device registered before the upgrade is approved.

- `headscale nodes list --filter approved=false` lists the waiting devices.
  `headscale nodes approve <node>` and `headscale nodes unapprove <node>` change
  one. Approval applies to the device, so all its nodes change together.
- A device that logs in through OIDC or with an ordinary auth key waits.
  `headscale auth register` approves the device it registers. So does a key
  made with `headscale auth keys create <owner> --preapproved`.
- `tailscale up` on a waiting device prints a link to `<server_url>/admin`.
  That page explains how to approve the device.
- The v2 API works as Tailscale does. `POST /api/v2/device/{id}/authorized`
  with `false` unapproves a device. `authorized` on a device shows its
  approval. `GET /api/v2/tailnet/-/settings` shows `devicesApprovalOn`. Change
  the setting in the configuration file: `PATCH` accepts only the current value.
- `preauthorized` on a v2 key decides whether its nodes join without approval. An
  OAuth client secret used as an auth key needs `preauthorized=true`.

See [Device approval](https://headscale.net/stable/ref/registration/#device-approval). [#3814](https://github.com/juanfont/headscale/pull/3814)

### TailSQL

`tailsql.enabled` runs [TailSQL](https://github.com/tailscale/tailsql), a read-only SQL web UI for the Headscale SQLite database. It joins your own tailnet as the node `tailsql` with `tag:tailsql`, and needs no auth key. A user can query it only with a grant that gives network access to `tag:tailsql` and the `tailscale.com/cap/tailsql` capability; see
[`tailsql`](https://headscale.net/stable/ref/configuration-options/#tailsql). With
`dns.certificates` it serves HTTPS.

A policy must list the tag: add `"tag:tailsql": []` to `tagOwners`. Without it, Headscale logs `tailsql stopped` and serves no TailSQL until the tag is added and Headscale restarts. [#3755](https://github.com/juanfont/headscale/pull/3755)

[#3679](https://github.com/juanfont/headscale/pull/3679)

### BREAKING

#### Database

- Headscale upgrades only from 0.29.x. Migrations for older releases are removed, and Headscale refuses to start on an older database. Upgrade one minor release at a time to the latest 0.29.x first. [#3352](https://github.com/juanfont/headscale/pull/3352) [#3650](https://github.com/juanfont/headscale/pull/3650)
- The `pre_auth_keys`, `api_keys`, `oauth_clients` and `oauth_access_tokens` tables are merged into `credentials` and dropped. The migration cannot be reversed. Take a backup before upgrading, as downgrading means restoring it. [#3352](https://github.com/juanfont/headscale/pull/3352)
- API key IDs are renumbered, as all credential kinds now share one ID sequence. Scripts that delete API keys by ID should look IDs up again or name the key by its prefix, `headscale api keys delete <prefix>`. [#3352](https://github.com/juanfont/headscale/pull/3352)
- Deleting a user now deletes its API keys, through every API, and clears the owner of its OAuth clients instead of leaving a dangling reference. [#3352](https://github.com/juanfont/headscale/pull/3352)
- A policy write deletes the older policies in the database. Export the policy history before you upgrade, and keep policy files in version control. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Existing route approvals count as manual. Nodes copy the ephemeral flag from their key. The migration cannot recover the flag if the key was already deleted. [#3619](https://github.com/juanfont/headscale/pull/3619)

#### Policy

- Tag ownership is direct. List each permitted user, group, or tag in the target's `tagOwners`. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Each grant `ip` entry accepts one port or range. Replace `"tcp:80,443"` with `"tcp:80", "tcp:443"`. [#3619](https://github.com/juanfont/headscale/pull/3619)
- A policy now has maximum sizes. Headscale refuses a policy that is too large: simplify the policy. A tailnet that grows past a limit keeps its policy and logs a warning. [#3619](https://github.com/juanfont/headscale/pull/3619) [#3847](https://github.com/juanfont/headscale/pull/3847) [#3877](https://github.com/juanfont/headscale/pull/3877)
- SSH `check` rejects tag or `autogroup:tagged` sources. Use user-owned sources or `accept`. Login `0` no longer means `root`. [#3619](https://github.com/juanfont/headscale/pull/3619)
- `tests.accept` checks every resolved destination node. Narrow assertions where needed. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Remove source address ranges from `tests` and `sshTests`. Replace `autogroup:member` in `sshTests` destinations. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Offline `policy set` checks user references, `tests`, and `sshTests`. [#3619](https://github.com/juanfont/headscale/pull/3619)
- A policy reference to a user matches the provider identifier first, then the email, then the username. A reference that matches several users fails a policy write; at startup and after a user update it is logged and matches nobody. A bare `@` matches nobody. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Headscale rejects empty policy writes. Use `{}` to allow all. [#3619](https://github.com/juanfont/headscale/pull/3619)
- A policy without `acls` or `grants` allows only tailnet addresses and approved routes. Hosts outside the tailnet cannot connect to nodes. Use `autogroup:danger-all` to allow all addresses. [#3649](https://github.com/juanfont/headscale/pull/3649)
- A user's devices are always peers of each other. The packet filter still controls access. [#3649](https://github.com/juanfont/headscale/pull/3649)
- SSH `dst` rejects `autogroup:member`, as Tailscale does. Use `autogroup:self`, tags, or the source's own user. A policy file that still uses it stops Headscale at startup. [#3343](https://github.com/juanfont/headscale/pull/3343)
- A grant with `via` accepts only prefixes, hosts and `autogroup:internet` as `dst`, as Tailscale does. A `dst` inside the Tailscale address ranges is rejected too, except the 4via6 range. Write a prefix the router serves, or `autogroup:internet`. [#3757](https://github.com/juanfont/headscale/pull/3757)
- `tagOwners` and `groups` reject `user:*@domain`, as Tailscale does. List the users. [#3757](https://github.com/juanfont/headscale/pull/3757)
- A stored policy that validation now refuses stops Headscale at startup, in `file` and `database` mode. A reload logs the error and keeps the policy in force. In database mode, store a corrected policy with `headscale policy set <path> --bypass-server-and-access-database-directly` while the server is stopped. [#3757](https://github.com/juanfont/headscale/pull/3757)
- An `app` grant that names a destination twice grants the capability once, as Tailscale does. [#3757](https://github.com/juanfont/headscale/pull/3757)

#### Nodes and routes

- An auth key is refused at registration once the policy no longer defines one of its tags, as Tailscale does. The client reports `key tagged with non-existent tag: <tag>`. Define the tag in `tagOwners` again or make a new key. [#3755](https://github.com/juanfont/headscale/pull/3755)
- A user who takes back a tagged node with a key of their own keeps its key expiry off and gets no expiry time, as Tailscale does. Before, the node got the configured `node.expiry` from now. Turn key expiry on for the node if you want it. [#3756](https://github.com/juanfont/headscale/pull/3756)
- Deleting a user keeps tagged auth keys they created. Revoke them separately. Headscale clears only their creator reference. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Nodes keep their creation key's ephemeral flag across key changes and key deletion. A user claim that removes tags makes the node permanent. Otherwise, delete and register the node again to change its lifetime. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Clients can shorten expiry, including on tagged nodes. Logout expires tagged nodes. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Reusing a node key keeps its expiry. Expired nodes must rotate node keys before login. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Spent, expired, or revoked auth keys can only wake existing live nodes. They cannot change ownership, tags, keys, or expiry. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Expiry or source-owner changes clear SSH check approvals. [#3619](https://github.com/juanfont/headscale/pull/3619)
- A node that withdraws a route loses the approval when only auto-approval granted it. Manual approvals, and approvals made before this upgrade, stay. Registration checks auto-approval again only after a key rotation or a change of advertised routes. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Route APIs and `autoApprovers.routes` reject host bits. Mask prefixes: `10.0.0.1/24` becomes `10.0.0.0/24`. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Exit routes need access to an internet address. Private-only rules no longer offer exit routes. [#3619](https://github.com/juanfont/headscale/pull/3619)
- A router approved for the address of another user's device gets that user's `autogroup:self` rule for it, and the two are peers, as Tailscale does. The other devices of the router's user list that device as a peer too. It does not list them. [#3757](https://github.com/juanfont/headscale/pull/3757)
- An `app` grant to `*` gives its sources the approved subnet routes, as Tailscale does. [#3757](https://github.com/juanfont/headscale/pull/3757)
- A node approved for only one of `0.0.0.0/0` and `::/0` is not offered as an exit node, as Tailscale does. Approve both. [#3757](https://github.com/juanfont/headscale/pull/3757)
- A node with only one of the two exit routes approved still shows as a peer on the routers of a `via` grant, when that route covers a source of the grant. The node does not see those routers. [#3757](https://github.com/juanfont/headscale/pull/3757)
- A `via` grant to `autogroup:internet` steers subnet routes to public prefixes too: sources get them only from routers with the `via` tag, as Tailscale does. [#3757](https://github.com/juanfont/headscale/pull/3757)
- An approved exit route covers the `dst` of a `via` grant: an exit node with the `via` tag gets the grant's rule, and for a public `dst` its sources get the exit routes, as Tailscale does. [#3757](https://github.com/juanfont/headscale/pull/3757)
- A node approved for a route over the address of a `via` router is no longer its peer for that alone. [#3757](https://github.com/juanfont/headscale/pull/3757)
- Two `via` grants with different tags for one source and one prefix serve the prefix from one router, elected over the routers of both grants, as Tailscale does. The source got no route before. [#3827](https://github.com/juanfont/headscale/pull/3827)
- `app` grants never offer exit routes. Exit nodes list the sources of an `app` grant to an internet address, as Tailscale does. [#3656](https://github.com/juanfont/headscale/pull/3656)
- HA and `via` groups choose the healthy, online router with the oldest control session. Reconnecting routers become standby. Routers that keep their session can regain routes. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Startup adds a suffix to duplicate node names; the lowest node ID keeps its name. The new names are in memory only. Check your MagicDNS names. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Registrations and renames avoid extra DNS record names. Collision names fit 63 bytes. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Startup refuses a node that has no address, or whose address another node also holds. Peers got an ambiguous address. Give each node an unused address from the configured prefixes in the nodes table. [#3757](https://github.com/juanfont/headscale/pull/3757)
- Peers see a disconnected node as offline after 15 seconds, not 10. HA failover starts 5 seconds later. [#3649](https://github.com/juanfont/headscale/pull/3649)

#### Users and OIDC

- An OIDC login replaces the stored email, and a missing, malformed or unverified email clears it. `oidc.require_verified_email: false` permits an unverified email. Review policies that refer to users by email. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Headscale rejects subjects changed by identifier cleanup. Avoid repeated or trailing slashes and surrounding whitespace. Use stable subjects. [#3619](https://github.com/juanfont/headscale/pull/3619)
- OIDC SSH checks are approved on the confirmation page. The provider callback no longer approves them. [#3619](https://github.com/juanfont/headscale/pull/3619)
- User names are checked by character, not byte: a name may now start with a Hebrew letter. A new one-character name outside ASCII (`李`), or a name that starts with a non-ASCII digit (`٠x`), is refused; a user that already has such a name keeps it. A policy that refers to a user by name can now match another user or nobody: refer to users by email or provider identifier. [#3752](https://github.com/juanfont/headscale/pull/3752)

#### Control protocol

- Peer `Hostinfo` contains hostname, OS, services except `peerapi-dns-proxy`, SSH host keys, and AppConnector. Self `Hostinfo` contains hostname, requested tags, advertised routes, and services. Other fields, including `ExitNodeID` and location, stay server-side. [#3619](https://github.com/juanfont/headscale/pull/3619)
- A peer whose key expired can show as online while it stays connected, but it has no endpoints and no DERP. The node's own entry stays authorized. Check `KeyExpiry`: `Expired` stays false. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Each node supports four map streams. A fifth stream closes the oldest. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Map entries carry no machine keys. Peer entries leave `MachineAuthorized` unset. Self entries have no `Cap`, `Online` or `LastSeen`. [#3636](https://github.com/juanfont/headscale/pull/3636)
- Without MagicDNS, `dns.base_domain` is not a search domain. [#3649](https://github.com/juanfont/headscale/pull/3649)
- A deleted node's map requests get a `404`, as Tailscale does, so its client no longer polls `/machine/map` in a tight loop. Tailscale 1.106 and later show "Device removed" and need a new login. Older clients retry until `tailscale up --force-reauth`. [#3692](https://github.com/juanfont/headscale/pull/3692)
- A tagged node sees itself as its own user, with the node name. `tailscale status` shows this name, not `tagged-devices`. Tagged nodes are not devices of one owner for Taildrop. [#3649](https://github.com/juanfont/headscale/pull/3649)

#### API

- The gRPC API is removed. All programmatic access goes through the HTTP API: API v0 at `/api/headscale/v0`, or `/api/v1` until 0.33 removes it. [#3324](https://github.com/juanfont/headscale/pull/3324)
- Errors for unknown users or nodes, malformed input and duplicate names return the correct `404`, 400 or `409` instead of `500`. [#3324](https://github.com/juanfont/headscale/pull/3324)
- The OpenAPI document is OpenAPI 3.1 at `/api/v1/openapi.yaml`, with docs at `/api/v1/docs`. It replaces Swagger 2.0 at `/swagger`. [#3324](https://github.com/juanfont/headscale/pull/3324)
- Renaming a user (`headscale users set --name`, `POST /api/v1/user/{id}/rename/{name}`) returns `400` for an OIDC user, whose name comes from the identity provider, and for an invalid user name. Both used to be accepted. [#3642](https://github.com/juanfont/headscale/pull/3642)
- The v1 API and `headscale auth keys list` hide revoked keys. `auth keys list --all` shows them. Deleting an ephemeral key that a node refers to revokes it, and the record stays. [#3619](https://github.com/juanfont/headscale/pull/3619)
- A write to a node (rename, expiry, routes, tags) whose node was deleted after it was read is "not found" in every API, where it succeeded before. `/api/v1` answers `404` to approve, reject or register of an auth request that was answered or timed out already, and `400` to a register of an SSH check. [#3743](https://github.com/juanfont/headscale/pull/3743) [#3822](https://github.com/juanfont/headscale/pull/3822)
- The API allows about 100 requests per client address per 10 seconds, across `/api/headscale/v0`, `/api/v2` and `/api/v1`. A request over the limit answers `429` with `Retry-After`. Tune it with `api.rate_limit.requests` and `api.rate_limit.window`, and behind a reverse proxy set `trusted_proxies`, or every client counts as the proxy. [#3847](https://github.com/juanfont/headscale/pull/3847)
- Policy checks run one at a time: a policy write, dry run or validation (every API) waits up to three seconds for the one running, then answers `503`, `unhealthy` with reason `policy_check_busy` in API v0, with `Retry-After` in v1 and v2. A reload waits its turn. [#3847](https://github.com/juanfont/headscale/pull/3847)

#### Configuration keys

- An unknown configuration key prevents Headscale from starting. An unknown `HEADSCALE_*` variable logs a warning. [#3674](https://github.com/juanfont/headscale/pull/3674)
- A removed key prevents Headscale from starting, and the error names its replacement. See the removed and renamed options below. [#3674](https://github.com/juanfont/headscale/pull/3674)
- Configuration keys are lower case: `Server_URL` is an unknown key. A key written both dotted and nested, such as `log.level` next to `log: {level: …}`, is an error. [#3674](https://github.com/juanfont/headscale/pull/3674) [#3677](https://github.com/juanfont/headscale/pull/3677)
- A key with no value, such as `v6:`, takes its default and logs a warning. Write `""` or `[]` to clear a key. [#3683](https://github.com/juanfont/headscale/pull/3683)
- A `HEADSCALE_*` variable set to `""` clears a key, as `""` does in the file. An empty variable still counts as unset. [#3683](https://github.com/juanfont/headscale/pull/3683)

#### Configuration values

- Configuration values are strongly typed. A value of the wrong type prevents Headscale from starting, also for a feature that is turned off. A duration needs a unit (`30s`, not `30`), and `log.level` must be a level name. [#3677](https://github.com/juanfont/headscale/pull/3677)
- Booleans must be `true` or `false`. Headscale reads YAML 1.2, where `yes`, `no`, `on` and `off` are text. They now prevent Headscale and the CLI from starting. [#3619](https://github.com/juanfont/headscale/pull/3619)
- `policy.mode` must be `file` or `database`. Another value used to start Headscale with no policy, allowing all traffic. [#3669](https://github.com/juanfont/headscale/pull/3669)
- `unix_socket_permission` must be a quoted octal string no higher than `"0777"`, such as `"0770"`. An unquoted number or an invalid value used to fall back to `0700` silently. [#3540](https://github.com/juanfont/headscale/pull/3540)
- The unix socket is created `0770`, as documented, when `unix_socket_permission` is unset. Before, it was `0700`. The socket gives full admin access, so check who is in its group before you upgrade. [#3540](https://github.com/juanfont/headscale/pull/3540)
- `database.sqlite.write_ahead_log: false` turns WAL off again. Since 0.27.0 it only skipped `wal_autocheckpoint`. SQLite now uses its rollback journal with `synchronous=FULL`, and a database left in WAL mode is converted when Headscale opens it. [#3689](https://github.com/juanfont/headscale/pull/3689)
- `derp.server.region_id` is required and positive when `derp.server.enabled` is true. Unset, it was 0, a region clients never connect to. [#3691](https://github.com/juanfont/headscale/pull/3691)
- `derp.server.ipv4` and `derp.server.ipv6` must be an address of their family, or empty. Another value used to make clients skip that family without resolving the hostname. The embedded DERP server is always published by the `server_url` hostname; leave both empty when clients should resolve it. [#3800](https://github.com/juanfont/headscale/pull/3800)
- An empty value is rejected where Headscale cannot run with it: `unix_socket`, `log.level`, `log.format`, an item in a list, one half of `tls.cert_path` and `tls.key_path`, and ACME without `tls.acme.http_listen_addr` or `tls.acme.cache_dir`. [#3687](https://github.com/juanfont/headscale/pull/3687) [#3691](https://github.com/juanfont/headscale/pull/3691)
- `prefixes.v4` must lie inside `100.64.0.0/10` and outside `100.115.92.0/23`, and `prefixes.v6` inside `fd7a:115c:a1e0::/48`. Headscale refuses to start with another prefix, or while a node holds an address outside these ranges. Give the nodes new addresses before you upgrade: see [How can I migrate back to the recommended IP prefixes?](https://headscale.net/stable/about/faq/#how-can-i-migrate-back-to-the-recommended-ip-prefixes) [#3757](https://github.com/juanfont/headscale/pull/3757)

#### Configuration files

- The configuration file must end in `.yaml`, `.yml`, `.json` or `.hujson`. [#3674](https://github.com/juanfont/headscale/pull/3674)
- `derp.paths` and `dns.extra_records_path` files must end in `.yaml`, `.yml`, `.json` or `.hujson`. The extension picks the format. [#3695](https://github.com/juanfont/headscale/pull/3695)
- A `derp.paths` file fails to load when it has neither regions nor `homeparams`, or a key that `tailcfg.DERPMap` does not have, such as a misspelt `regionscore`. [#2932](https://github.com/juanfont/headscale/pull/2932)
- A `derp.paths` entry must be a regular file or a link to one. A pipe, a device or a directory fails to load, at startup, on every refresh and in `headscale check`. [#3763](https://github.com/juanfont/headscale/pull/3763)
- A DERP map from `derp.paths` or `derp.urls` must meet the region rules Tailscale applies to a policy `derpMap`: each region's `regionid` matches its key, each node's `regionid` matches its region, and a region has at least one node. [#2932](https://github.com/juanfont/headscale/pull/2932)
- `database.sqlite.path` names the file literally. Before, SQLite cut the path at `?` or `#` and decoded `%XX`, so Headscale opened another file. A path with `%`, `?` or `#` now opens a different file than before: move the database to the configured path before upgrading, or Headscale starts with an empty one. [#3678](https://github.com/juanfont/headscale/pull/3678)

#### Server and packaging

- Headscale's own ACME certificate is managed by CertMagic instead of autocert. The first start registers a new ACME account and obtains a new certificate in `tls.acme.cache_dir`. [#3554](https://github.com/juanfont/headscale/pull/3554)
- Debug hosts must be localhost, an IP, or the configured `server_url` or `metrics_listen_addr` host. `/metrics` accepts other hosts. [#3619](https://github.com/juanfont/headscale/pull/3619)
- `/debug/config` prints the configuration as `headscale generate config --running` does, in JSON: key names such as `server_url` instead of Go field names such as `ServerURL`, and durations as text such as `3h` instead of nanoseconds. Update scripts that read it. [#3677](https://github.com/juanfont/headscale/pull/3677)
- `headscale serve` exits with status 78 when it rejects the configuration file it loaded. The deb package and the NixOS module leave it stopped instead of restarting it. The deb package starts or restarts Headscale only when `headscale check config` passes. [#3683](https://github.com/juanfont/headscale/pull/3683)
- The root `config-example.yaml` is removed. `headscale generate config` prints it, and packagers can run it at build time. [#3680](https://github.com/juanfont/headscale/pull/3680)
- `HEADSCALE_DEBUG_TAILSQL_ENABLED`, `HEADSCALE_DEBUG_TAILSQL_STATE_DIR` and `TS_AUTHKEY` no longer start TailSQL on an external tailnet. Use `tailsql.enabled` and `tailsql.state_dir`, which join Headscale's own tailnet. [#3679](https://github.com/juanfont/headscale/pull/3679)
- The flake's `overlays.default` builds Headscale with your nixpkgs and Headscale's pinned Go, and adds only `headscale` and `hi`. It no longer replaces `go_latest`, `gotestsum`, `gotests`, `gofumpt`, `gotools` or `golangci-lint-langserver`. [#3768](https://github.com/juanfont/headscale/pull/3768)
- The flake's pins are [tack](https://github.com/manic-systems/tack) pins in `.tack/`, fetched only when used; `flake.lock` holds only an empty placeholder. `inputs.headscale.inputs.{nixpkgs,go,flake-utils}.follows` still replace them. [#3768](https://github.com/juanfont/headscale/pull/3768)
- The systemd units use `Type=notify`: `headscale serve` sends `READY=1` once every listener is bound and `STOPPING=1` when it starts to stop. A unit file of your own needs the same, or a Headscale older than 0.30 under the new unit never reports ready. [#3782](https://github.com/juanfont/headscale/pull/3782)
- `headscale serve` refuses to start while another Headscale serves its `unix_socket` or holds its database: a lock file next to a SQLite database file (not `:memory:`), an advisory lock on PostgreSQL. [#3782](https://github.com/juanfont/headscale/pull/3782)
- A second SIGINT or SIGTERM during the stop ends the process at once. SIGQUIT exits with a goroutine dump, as Go programs do, instead of stopping gracefully. SIGHUP during startup no longer kills the server. [#3782](https://github.com/juanfont/headscale/pull/3782)
- The stop waits at most 25 seconds for clients, up from 3, then closes what is left: HTTP connections, Noise tunnels and DERP clients. [#3782](https://github.com/juanfont/headscale/pull/3782)
- Go embedders: `hscontrol.NewHeadscale`, `state.NewState` and `db.NewHeadscaleDatabase` take a context, which stops startup. [#3782](https://github.com/juanfont/headscale/pull/3782)
- `trusted_proxies` honours only `X-Forwarded-For`, read from the right past the trusted ranges. `True-Client-IP` and `X-Real-IP` are no longer read: proxies such as nginx pass a client's own values on, so a client could pick its address. Make the proxy add the client to `X-Forwarded-For`, as nginx with `$proxy_add_x_forwarded_for`, Caddy, Traefik and Apache's `mod_proxy` do. [#3847](https://github.com/juanfont/headscale/pull/3847)

#### Removed and renamed configuration options

The [removed keys](https://headscale.net/stable/ref/configuration-options/#removed-keys) reference has the full list, with older releases.

| What                                                                                                                             | Why                                                                  | Now                                      | PR                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- | ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `tls_cert_path`, `tls_key_path`                                                                                                  | Moved under `tls`                                                    | `tls.cert_path`, `tls.key_path`          | [#3554](https://github.com/juanfont/headscale/pull/3554) [#3674](https://github.com/juanfont/headscale/pull/3674) |
| `tls_letsencrypt_*`                                                                                                              | Moved under `tls.acme`                                               | `tls.acme.*`                             | [#3554](https://github.com/juanfont/headscale/pull/3554) [#3674](https://github.com/juanfont/headscale/pull/3674) |
| `acme_url`, `acme_email`                                                                                                         | Moved under `tls.acme`                                               | `tls.acme.url`, `tls.acme.email`         | [#3554](https://github.com/juanfont/headscale/pull/3554) [#3674](https://github.com/juanfont/headscale/pull/3674) |
| `oidc.client_secret_path`                                                                                                        | Replaced by `file:` secrets                                          | `oidc.client_secret: "file:<path>"`      | [#3674](https://github.com/juanfont/headscale/pull/3674)                                                          |
| `grpc_listen_addr`, `grpc_allow_insecure`                                                                                        | gRPC is removed                                                      | Remove                                   | [#3674](https://github.com/juanfont/headscale/pull/3674)                                                          |
| `derp.server.stun.enabled`                                                                                                       | Never read. STUN is always served.                                   | Remove                                   | [#3677](https://github.com/juanfont/headscale/pull/3677)                                                          |
| `tuning.notifier_send_timeout`                                                                                                   | Had no effect                                                        | Remove                                   | [#3677](https://github.com/juanfont/headscale/pull/3677)                                                          |
| `changes_check_interval`, `node_update_check_interval`, `metrics_enabled`, `oidc.namespace`, `oidc.user`, `tls_client_auth_mode` | Not read by 0.29 either. They were ignored until now.                | Remove                                   | [#3674](https://github.com/juanfont/headscale/pull/3674)                                                          |
| `database.gorm.prepare_stmt`                                                                                                     | The prepared statement cache is always off: it could block on SQLite | Remove                                   | [#3674](https://github.com/juanfont/headscale/pull/3674)                                                          |
| `disable_check_updates`                                                                                                          | Named for what it does, not for what it stops                        | `check_updates`, with the opposite value | [#3816](https://github.com/juanfont/headscale/pull/3816)                                                          |
| `derp.server.automatically_add_embedded_derp_region`                                                                             | Shorter                                                              | `derp.server.add_region_to_map`          | [#3816](https://github.com/juanfont/headscale/pull/3816)                                                          |
| `oidc.allowed_users`                                                                                                             | It lists email addresses                                             | `oidc.allowed_emails`                    | [#3816](https://github.com/juanfont/headscale/pull/3816)                                                          |
| `oidc.email_verified_required`                                                                                                   | Reads as what it does                                                | `oidc.require_verified_email`            | [#3816](https://github.com/juanfont/headscale/pull/3816)                                                          |
| `oidc.only_start_if_oidc_is_available`                                                                                           | Shorter                                                              | `oidc.require_provider_at_startup`       | [#3816](https://github.com/juanfont/headscale/pull/3816)                                                          |
| `derp.auto_update_enabled`, `derp.update_frequency`                                                                              | One key; `0` turns the refresh off                                   | `derp.refresh_interval`                  | [#3816](https://github.com/juanfont/headscale/pull/3816)                                                          |

#### New and changed configuration defaults

| Option                              | Before                 | Now                                       | Effect                                                                                                                                                     |
| ----------------------------------- | ---------------------- | ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `listen_addr`                       | None, a random port    | `0.0.0.0:8080`                            | Listens on every IPv4 and IPv6 address. A firewall that covers only IPv4 leaves the port open on IPv6.                                                     |
| `prefixes.v4`, `prefixes.v6`        | None, one was required | `100.64.0.0/10`, `fd7a:115c:a1e0::/48`    | A configuration with one family now gives new nodes both. `POST /api/v1/node/backfillips` adds the other to existing nodes; the CLI has no command for it. |
| `derp.urls`                         | None                   | Tailscale's DERP map                      | Clients can use Tailscale's relays.                                                                                                                        |
| `derp.refresh_interval`             | Off                    | `3h`                                      | The DERP map is refreshed every 3 hours. `0` turns it off.                                                                                                 |
| `dns.base_domain`                   | `""`                   | `tailnet.internal`                        | MagicDNS stays on by default, now under this name. With `dns.magic_dns: false`, node names become FQDNs under it.                                          |
| `node.ephemeral.inactivity_timeout` | `120s`                 | `30m`                                     | The value of every shipped example since 0.23.                                                                                                             |
| `tls.acme.cache_dir`                | `/var/www/.cache`      | `/var/lib/headscale/cache`                | The ACME account and certificates are stored here.                                                                                                         |
| `dns.challenge.resolvers`           | New option             | Quad9: `9.9.9.9:53`, `149.112.112.112:53` | Only used for DNS-01 challenges, when `dns.challenge.provider` is set.                                                                                     |
| `noise.private_key_path`            | Required               | `/var/lib/headscale/noise_private.key`    | No longer has to be set.                                                                                                                                   |
| `database.type`                     | Required               | `sqlite`                                  | No longer has to be set.                                                                                                                                   |
| `database.sqlite.path`              | Required for SQLite    | `/var/lib/headscale/db.sqlite`            | No longer has to be set.                                                                                                                                   |

[#3683](https://github.com/juanfont/headscale/pull/3683), except `tls.acme.cache_dir` ([#3554](https://github.com/juanfont/headscale/pull/3554)) and `dns.challenge.resolvers` ([#3680](https://github.com/juanfont/headscale/pull/3680)).

#### CLI

The CLI is redesigned. [CLI redesigned](#new-command-line) lists every command and flag that changed. [#3324](https://github.com/juanfont/headscale/pull/3324) [#3668](https://github.com/juanfont/headscale/pull/3668) [#3669](https://github.com/juanfont/headscale/pull/3669) [#3680](https://github.com/juanfont/headscale/pull/3680) [#3743](https://github.com/juanfont/headscale/pull/3743) [#3879](https://github.com/juanfont/headscale/pull/3879)

#### NixOS module

- The module now uses Headscale's own options, strongly typed and in sync with Headscale: a configuration that evaluates also works in Headscale. `settings.server_url` has no default: set it. [#3680](https://github.com/juanfont/headscale/pull/3680) [#3682](https://github.com/juanfont/headscale/pull/3682)
- Secrets are kept out of the Nix store: a secret option only accepts a `file:` reference, not a literal value. Load the secret with `LoadCredential`, as `nix/README.md` shows. [#3680](https://github.com/juanfont/headscale/pull/3680) [#3682](https://github.com/juanfont/headscale/pull/3682)
- A configuration or policy that Headscale rejects fails `nixos-rebuild build` and stops a switch, to prevent the system from going into a bad state. Disable the checks with `check.config = false` and `check.policy = false`. See `nix/README.md`. [#3682](https://github.com/juanfont/headscale/pull/3682)
- The CLI on the server works without configuration. `/etc/headscale/config.yaml` is no longer written: drop `-c /etc/headscale/config.yaml` from scripts. [#3682](https://github.com/juanfont/headscale/pull/3682)
- `settings.cli` fails evaluation. A CLI for a remote server is configured per user, in `~/.config/headscale/config.yaml` or with `HEADSCALE_CLI_*` variables. [#3682](https://github.com/juanfont/headscale/pull/3682)
- `services.headscale.user` and `services.headscale.group` are read-only: the module creates the `headscale` account, and the service and the pre-switch check both run as it. Remove both settings. [#3682](https://github.com/juanfont/headscale/pull/3682)
- `services.headscale.package` defaults to this flake's Headscale, as the checks need `headscale check`. [#3682](https://github.com/juanfont/headscale/pull/3682)

These options now take Headscale's defaults: [#3683](https://github.com/juanfont/headscale/pull/3683)

| Option                           | Before           | Now                |
| -------------------------------- | ---------------- | ------------------ |
| `settings.listen_addr`           | `127.0.0.1:8080` | `0.0.0.0:8080`     |
| `settings.derp.refresh_interval` | `24h`            | `3h`               |
| `settings.dns.base_domain`       | `""`             | `tailnet.internal` |

<details>

<summary>Removed and renamed options of the NixOS module</summary>

Every option below is under `services.headscale`.

| Before                                                                         | Now                                                                                                                                                                                                                                                                       |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `address` and `port`                                                           | `settings.listen_addr`, such as `"0.0.0.0:8080"`; an IPv6 address goes in brackets, `"[::]:443"`                                                                                                                                                                          |
| `port`, read by another module                                                 | It fails evaluation; for nixpkgs' `services.headplane`, set `services.headplane.settings.headscale.url`                                                                                                                                                                   |
| `serverUrl`                                                                    | `settings.server_url`                                                                                                                                                                                                                                                     |
| `logLevel`                                                                     | `settings.log.level`                                                                                                                                                                                                                                                      |
| `ephemeralNodeInactivityTimeout`, `settings.ephemeral_node_inactivity_timeout` | `settings.node.ephemeral.inactivity_timeout`                                                                                                                                                                                                                              |
| `derp.autoUpdate`, `derp.auto_update_enable`, `derp.updateFrequency`           | `settings.derp.refresh_interval`; `0` turns the refresh off                                                                                                                                                                                                               |
| `derp.paths`                                                                   | `settings.derp.paths`                                                                                                                                                                                                                                                     |
| `derp.urls`                                                                    | `settings.derp.urls`                                                                                                                                                                                                                                                      |
| `openIdConnect.clientId`                                                       | `settings.oidc.client_id`                                                                                                                                                                                                                                                 |
| `openIdConnect.issuer`                                                         | `settings.oidc.issuer`                                                                                                                                                                                                                                                    |
| `openIdConnect.clientSecretFile`                                               | `settings.oidc.client_secret = "file:\${CREDENTIALS_DIRECTORY}/<name>"` with `LoadCredential`, as in `nix/README.md`                                                                                                                                                      |
| `openIdConnect.domainMap`                                                      | Nothing: Headscale no longer uses it                                                                                                                                                                                                                                      |
| `tls.certFile`                                                                 | `settings.tls.cert_path`                                                                                                                                                                                                                                                  |
| `tls.keyFile`                                                                  | `settings.tls.key_path`                                                                                                                                                                                                                                                   |
| `tls.letsencrypt.challengeType`                                                | `settings.tls.acme.challenge_type`                                                                                                                                                                                                                                        |
| `tls.letsencrypt.hostname`                                                     | `settings.tls.acme.hostname`                                                                                                                                                                                                                                              |
| `tls.letsencrypt.httpListen`                                                   | `settings.tls.acme.http_listen_addr`                                                                                                                                                                                                                                      |
| `settings.tls_*`                                                               | `settings.tls.*`                                                                                                                                                                                                                                                          |
| `settings.dns.split`                                                           | `settings.dns.nameservers.split`                                                                                                                                                                                                                                          |
| `user`, `group`                                                                | Nothing: both are read-only, and Headscale runs as `headscale:headscale`. Give `headscale` access to files elsewhere with `users.users.headscale.extraGroups` or the file's group. If a separate `headscale` account already existed, switch once with `NIXOS_NO_CHECK=1` |
| `settings.cli`, `settings."cli.api_key"`                                       | `cli.address` and `cli.api_key` in `~/.config/headscale/config.yaml`, or `HEADSCALE_CLI_*` variables; the CLI on the server needs neither                                                                                                                                 |
| A literal `settings.oidc.client_secret` or `settings.database.postgres.pass`   | `"file:\${CREDENTIALS_DIRECTORY}/<name>"` with `LoadCredential`, as in `nix/README.md`                                                                                                                                                                                    |
| `settings.database.postgres.password_file`, `settings.oidc.client_secret_path` | `settings.database.postgres.pass`, `settings.oidc.client_secret`: `"file:<the same path>"`, or `LoadCredential` as in `nix/README.md`                                                                                                                                     |
| A key or state path given as a Nix path or a relative path                     | An absolute path outside the Nix store, such as `"/var/lib/headscale/noise_private.key"`                                                                                                                                                                                  |
| A listen address without a port, a duration without a unit                     | A port and a unit: `"0.0.0.0:8080"`, `"30s"`                                                                                                                                                                                                                              |

</details>

### Changes

#### Database

- A PostgreSQL password, host, user or database name with spaces, quotes or other reserved characters no longer breaks the database connection. [#3477](https://github.com/juanfont/headscale/pull/3477)

#### Policy

- SSH `localpart:` rules ignore email local parts that are only digits. `0@domain` no longer maps to `root`. [#3649](https://github.com/juanfont/headscale/pull/3649)
- `user:*@domain` matches the users of that email domain. [#3649](https://github.com/juanfont/headscale/pull/3649)
- Tagged nodes do not get `is-admin`. [#3649](https://github.com/juanfont/headscale/pull/3649)
- A policy write that changes nothing sends no map and keeps SSH check approvals. [#3649](https://github.com/juanfont/headscale/pull/3649)
- Approved routes that a node withdraws stay in wildcard sources. [#3649](https://github.com/juanfont/headscale/pull/3649)
- Policy `tests` reject `autogroup:member` as a source. [#3649](https://github.com/juanfont/headscale/pull/3649)
- `ssh-behavior-v1` is documented. Headscale does not set it. [#3649](https://github.com/juanfont/headscale/pull/3649)
- Errors in SSH rules start with `[ssh]` and use Tailscale's wording, for example `[ssh] users must be specified`. An undefined group reads `group not found`. [#3343](https://github.com/juanfont/headscale/pull/3343)
- An SSH rule may target a user from a group whose only member is that user, as Tailscale does. [#3343](https://github.com/juanfont/headscale/pull/3343)
- The policy accepts a `derpMap` that adds or removes DERP regions, with the rules and error messages of Tailscale. [#2932](https://github.com/juanfont/headscale/pull/2932)
- A node keeps its `via` exit nodes when it also matches an `app` grant to `*`, as Tailscale does. [#3566](https://github.com/juanfont/headscale/pull/3566)
- Packet filters are written as Tailscale does: node addresses one by one, the internet as address ranges, and `via` rules never merged with other rules. Rules naming many nodes send longer filters, and every node gets one full filter update after upgrading. [#3566](https://github.com/juanfont/headscale/pull/3566)
- `via` applies only to the `ip` part of a grant, as Tailscale does. `app` peers its sources with every node serving the destination, and its routes follow the primary router, also beside an `ip` part with `via`. [#3637](https://github.com/juanfont/headscale/pull/3637)
- Headscale no longer sends a subnet router a capability for its subnet, as Tailscale does. [#3637](https://github.com/juanfont/headscale/pull/3637)
- A `via` router that is also a source no longer peers with others serving the route. A router inside a subnet source no longer misses `via` routes. [#3637](https://github.com/juanfont/headscale/pull/3637)
- Exit nodes get the subnet routes behind the sources of a rule to `autogroup:internet`, as Tailscale does. Traffic to a source's own subnet also goes through the exit node. [#3757](https://github.com/juanfont/headscale/pull/3757)
- `tagOwners` accepts `autogroup:member` for all members and `autogroup:tagged` for all tagged devices and credentials. [#3869](https://github.com/juanfont/headscale/pull/3869)
- Grants accept the `tailscale.com/cap/secrets` capability, which setec uses. [#3340](https://github.com/juanfont/headscale/pull/3340)
- A port range with a stray hyphen, such as `80--90`, is rejected. Before, it was read as `80-90`. [#3771](https://github.com/juanfont/headscale/pull/3771)
- `nodeAttrs` do not narrow `suggest-exit-node`: every approved exit node is suggested, as Tailscale does. [#3804](https://github.com/juanfont/headscale/pull/3804)
- A policy file below a symlinked directory, such as a Kubernetes ConfigMap mount, reloads when it changes. [#3820](https://github.com/juanfont/headscale/pull/3820)

#### Nodes and routes

- A login on a device with several tagged nodes renews the node its client is, by its node key. One of them was picked at random, so a login could renew another node or add a device. [#3880](https://github.com/juanfont/headscale/pull/3880)
- A rejected registration answers the waiting node with the rejection, and `tailscale up` shows it and stops. It used to wait on a new auth URL with no reason shown. [#3840](https://github.com/juanfont/headscale/pull/3840)
- A login refused over requested tags shows the reason on the browser's error page. It used to be a generic 500 page. [#3840](https://github.com/juanfont/headscale/pull/3840)
- An auth key is accepted with whitespace around it. The Android app sends a pasted key untrimmed and shows no error when it is refused. [#3726](https://github.com/juanfont/headscale/pull/3726)
- A node name follows a new hostname at login, unless an administrator set the name. [#3649](https://github.com/juanfont/headscale/pull/3649)
- A logout from a deleted device does not register the device again. [#3649](https://github.com/juanfont/headscale/pull/3649)
- A logout that arrives after the device logged in again under a new node key no longer logs out or deletes the new login. [#3823](https://github.com/juanfont/headscale/pull/3823)
- An HA router that reconnects while it is being probed keeps its routes. A probe timeout of its old session no longer marks the new session unhealthy. [#3837](https://github.com/juanfont/headscale/pull/3837)
- An offline router moves its routes in one map update. [#3649](https://github.com/juanfont/headscale/pull/3649)
- A relogin that removes the key expiry updates peers. [#3649](https://github.com/juanfont/headscale/pull/3649)
- Refused requested tags return the error text without a prefix. [#3649](https://github.com/juanfont/headscale/pull/3649)
- A key expiry write that leaves what peers see unchanged sends them no update: the switch set to the value it has, `POST /device/{id}/expire` while key expiry is off, or turning key expiry off on a node whose expiry is the zero time. The time is still stored. [#3736](https://github.com/juanfont/headscale/pull/3736)
- A node keeps its expiry time when its key expiry is turned off, as Tailscale does. The time counts again when key expiry is turned on. [#3718](https://github.com/juanfont/headscale/pull/3718)
- After the upgrade, a tagged node keeps an expiry that it got on 0.29.3 or later, from `headscale nodes expire` or a logout. A tagged node without one gets key expiry off. A login with a tagged key turns key expiry off and keeps the time. [#3735](https://github.com/juanfont/headscale/pull/3735)
- A registration request from a client below the minimum supported version is rejected before it can log a node out, use an auth key or start a login. [#3519](https://github.com/juanfont/headscale/pull/3519)
- A node re-registering with a spent, expired or revoked auth key is rejected if it expired or changed node key while the re-registration was in flight. [#3525](https://github.com/juanfont/headscale/pull/3525)
- Renaming a node stores the name in lowercase. A node renamed with uppercase letters before gets no certificate name until it is renamed again. [#3554](https://github.com/juanfont/headscale/pull/3554)
- Node joins and deletions under churn, especially in tailnets with many tags, no longer stall registrations, map updates and API requests. Ephemeral nodes are cleaned up within seconds instead of minutes. [#3575](https://github.com/juanfont/headscale/pull/3575)
- Ephemeral nodes that register but never connect are removed after `node.ephemeral.inactivity_timeout` instead of staying until restart. [#3545](https://github.com/juanfont/headscale/pull/3545)
- Cleanup timers spare tagged nodes claimed by users. [#3545](https://github.com/juanfont/headscale/pull/3545) [#3619](https://github.com/juanfont/headscale/pull/3619)
- Nodes stay ephemeral after key deletion. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Routers receive their own approved routes regardless of policy. [#3619](https://github.com/juanfont/headscale/pull/3619)
- An approval of a login that another approval already decided is refused. Two approvals can no longer both register one login. [#3757](https://github.com/juanfont/headscale/pull/3757)
- A late or repeated follow-up of a login gets the verdict the login already reached, instead of starting over. A follow-up whose node is gone starts the login over. [#3757](https://github.com/juanfont/headscale/pull/3757)
- The IP allocators never hand out an address in `fd7a:115c:a1e0:b1a::/64`. The Tailscale client reads that range as IPv4 routes mapped into IPv6 (4via6). The random strategy could draw one, and a node with that address did not work. [#3757](https://github.com/juanfont/headscale/pull/3757)
- An ephemeral node whose key has expired is deleted when it logs out, as any other ephemeral node is. It was answered as expired and kept until the inactivity timeout. [#3845](https://github.com/juanfont/headscale/pull/3845)

#### Users and OIDC

- A user name may start with a digit 0-9. Other rules stay. An OIDC user whose `preferred_username` starts with one gets it as its stored name at the next login, and a policy reference by that name can newly match it. [#3839](https://github.com/juanfont/headscale/pull/3839)
- A user name that matches no user is "not found", not "multiple users match query". An ambiguous match lists the matching users. [#3476](https://github.com/juanfont/headscale/pull/3476)
- Deleting a user that still owns nodes lists the nodes (ID and hostname) that must be deleted first. [#3475](https://github.com/juanfont/headscale/pull/3475)
- User renames and OIDC updates refresh node users and clients without restarting Headscale. [#3619](https://github.com/juanfont/headscale/pull/3619)
- Two clients of a new OIDC user that log in at the same time both succeed. Before, one got a `500`. [#3675](https://github.com/juanfont/headscale/pull/3675)

#### Control protocol

- DERP map refreshes keep the node order. Clients keep their home relay. [#3649](https://github.com/juanfont/headscale/pull/3649)
- The embedded STUN server no longer returns IPv4 addresses as IPv4-mapped IPv6 addresses (`::ffff:a.b.c.d`). [#3662](https://github.com/juanfont/headscale/pull/3662)
- Nodes with `disable-ipv4` get their peers over IPv6 only. [#3649](https://github.com/juanfont/headscale/pull/3649)
- `AllowedIPs` list the node's own addresses first. `tailscale whois` reads them in this order. [#3649](https://github.com/juanfont/headscale/pull/3649)
- Headscale uses less CPU on large tailnets when node tags, owners, IPs or routes change. [#3501](https://github.com/juanfont/headscale/pull/3501)
- DERP client verification, in the embedded DERP server and the `/verify` endpoint, is faster on large tailnets. [#3520](https://github.com/juanfont/headscale/pull/3520)
- Map sessions that fall behind during update bursts are no longer dropped. A session is only closed once it stops reading or a newer session of the same node replaces it. [#3575](https://github.com/juanfont/headscale/pull/3575)
- Shutdown keeps the last seen time of connected nodes. [#3575](https://github.com/juanfont/headscale/pull/3575)
- With MagicDNS on, exit nodes refuse DNS queries for names under `dns.base_domain`, as Tailscale does. Clients cannot read the tailnet's names through an exit node. Reverse lookups still pass. [#3636](https://github.com/juanfont/headscale/pull/3636)
- Peers get a node's last seen time when it goes offline, not at the next full map. [#3636](https://github.com/juanfont/headscale/pull/3636)
- With MagicDNS on, Headscale no longer sends reverse DNS routes for `prefixes`, as Tailscale does: clients add them. Before, a `prefixes.v4` subset such as `100.64.0.0/24` sent 256 routes, which overflowed the domain limit of systemd-resolved and dropped reverse DNS. [#3482](https://github.com/juanfont/headscale/pull/3482)
- Peers drop a node's old disco key when the node reports none. Before, peers kept the old key. [#3757](https://github.com/juanfont/headscale/pull/3757)

#### API

- Expiring or deleting a non-existent auth key returns an error instead of silently succeeding. [#3324](https://github.com/juanfont/headscale/pull/3324)
- `POST /api/v1/node/backfillips` sends the new IPs to connected clients. The `headscale nodes backfillips` command is removed (see "CLI redesigned"). [#3501](https://github.com/juanfont/headscale/pull/3501)
- The v1 API stores an API key or auth key created without `expiration` as one that never expires, and reports `null`. Before, the key was stored as expired and refused on first use. Keys created this way before stay expired: create new ones. [#3254](https://github.com/juanfont/headscale/pull/3254)
- The v1 API returns `409 Conflict`, not `500`, when a user create or rename asks for a name another local user has. Its OpenAPI document declares the `409`. A name that only OIDC users hold stays allowed. [#3717](https://github.com/juanfont/headscale/pull/3717) [#3736](https://github.com/juanfont/headscale/pull/3736)
- The v1 API reads requests and answers as 0.29 did, so web UIs keep working: error bodies, query parameters and body member names are unchanged. [#3748](https://github.com/juanfont/headscale/pull/3748)
- The generated Go client `gen/client/v1` is removed, as nothing in Headscale calls `/api/v1` any more. Generate a client from `/api/v1/openapi.yaml`, or move to API v0. [#3743](https://github.com/juanfont/headscale/pull/3743)
- `/api/v1/auth/approve` approves only an SSH check. It returns `400` for a pending node registration. Approving one finished the login without creating its node, so its client started over. [#3757](https://github.com/juanfont/headscale/pull/3757)
- `GET /api/v1/node` stays consistent during a route failover. Before, a prefix could be listed under two routers, or under none. [#3829](https://github.com/juanfont/headscale/pull/3829)
- Of two concurrent deletes of one node, `DELETE /api/v1/node/{id}` answers the one that finds the node gone with `404`, not with success. [#3842](https://github.com/juanfont/headscale/pull/3842)

#### Configuration

- A `derp.urls` or `derp.paths` source that fails to load (unreachable, an HTTP status other than 200, or an invalid map) is logged as a warning and skipped instead of stopping Headscale from starting. Headscale still refuses to start when no DERP region remains. A refresh with a failing source keeps the previous map. [#3665](https://github.com/juanfont/headscale/pull/3665)
- `derp.paths` files may be Tailscale JSON or HuJSON DERP maps as well as YAML. [#3507](https://github.com/juanfont/headscale/pull/3507)
- `dns.extra_records_path` files may be HuJSON or YAML as well as JSON. [#3507](https://github.com/juanfont/headscale/pull/3507)
- A `derp.paths` region set to `null` removes that region again, as documented. [#3507](https://github.com/juanfont/headscale/pull/3507)
- `derp.paths` files may set `homeparams.regionscore` to make clients prefer or avoid DERP regions. [#2932](https://github.com/juanfont/headscale/pull/2932)
- `dns.certificates.enabled` and `dns.certificates.zone` let nodes get TLS certificates. [#3554](https://github.com/juanfont/headscale/pull/3554)
- The new `dns.challenge.provider`, `dns.challenge.propagation_timeout` and `dns.challenge.resolvers` options configure ACME DNS-01 challenges. [#3554](https://github.com/juanfont/headscale/pull/3554)
- A non-string `dns.challenge.provider` setting, such as acme-dns `config`, takes `file:<path>` to a file holding its JSON value. [#3660](https://github.com/juanfont/headscale/pull/3660)
- `tls.acme.challenge_type` accepts `DNS-01`, using `dns.challenge.provider`. [#3554](https://github.com/juanfont/headscale/pull/3554)
- Headscale rejects overlapping TCP listener bindings, such as `listen_addr` and ACME HTTP-01 on port 80, at config load. [#3236](https://github.com/juanfont/headscale/pull/3236)
- Configuration and bind errors report every problem at once, name the configuration key and say how to fix it. [#3236](https://github.com/juanfont/headscale/pull/3236)
- `.json` files in `dns.extra_records_path` and `derp.paths` may contain comments and trailing commas, like `.hujson` files. [#3634](https://github.com/juanfont/headscale/pull/3634)
- The configuration search path now also includes `$XDG_CONFIG_HOME/headscale` and `$XDG_CONFIG_DIRS`, and the files `config.json` and `config.hujson`. [#3674](https://github.com/juanfont/headscale/pull/3674)
- `HEADSCALE_DEBUG_DUMP_CONFIG` prints the configuration as YAML, with secrets redacted. [#3677](https://github.com/juanfont/headscale/pull/3677)
- `dns.override_local_dns: true` no longer requires `dns.nameservers.global`. Headscale used to refuse to start without one. Clients now keep their own DNS servers until a global nameserver is set. [#3683](https://github.com/juanfont/headscale/pull/3683)

#### Server and packaging

- `/ready` answers `503` while Headscale starts or stops, for a readiness probe or load balancer. `/health` stays a liveness check. [#3782](https://github.com/juanfont/headscale/pull/3782)
- A stop with `tailsql.enabled` exits 0 instead of 1. A failed start closes the database and removes the unix socket it bound. [#3782](https://github.com/juanfont/headscale/pull/3782)
- A SIGHUP reloads the certificate from `tls.cert_path` and `tls.key_path` without a restart. A certificate that cannot be loaded or is not valid is logged as an error, and the previous one keeps serving. [#3633](https://github.com/juanfont/headscale/pull/3633)
- A STUN listen address that cannot be bound stops Headscale after a graceful shutdown, with the same error and hint as the other listeners. A server component that fails while running shuts Headscale down instead of leaving it half running. [#3663](https://github.com/juanfont/headscale/pull/3663)
- The systemd service file is hardened further. [#3341](https://github.com/juanfont/headscale/pull/3341)
- Deleting an ephemeral node no longer logs a spurious `ephemeral node deletion failed` error later. [#3575](https://github.com/juanfont/headscale/pull/3575)
- Embedding Headscale is now easier: start from `config.Default()`, set `server_url` and pass it to `hscontrol.NewHeadscale`, which validates it. [#3677](https://github.com/juanfont/headscale/pull/3677) [#3683](https://github.com/juanfont/headscale/pull/3683)
- A DERP map refresh that retries an unreachable source no longer delays node expiry and other scheduled tasks. [#3683](https://github.com/juanfont/headscale/pull/3683)
- The flake's `headscale-docker` image carries CA certificates, so it can fetch HTTPS DERP maps. [#3683](https://github.com/juanfont/headscale/pull/3683)

#### CLI

- `headscale auth keys create` takes the user by name or email as well as by ID. 0.29's `preauthkeys create --user` took an ID only. [#3743](https://github.com/juanfont/headscale/pull/3743)

#### NixOS module

- The NixOS module's `headscale` service supports `systemctl reload`. [#3633](https://github.com/juanfont/headscale/pull/3633)
- `headscale generate nixos-options` is new. Each release attaches its output as `headscale-nixos-options.nix`. [#3680](https://github.com/juanfont/headscale/pull/3680)
- The NixOS unit no longer has `CAP_CHOWN`: its capability set is empty unless `listen_addr` needs `CAP_NET_BIND_SERVICE`. [#3682](https://github.com/juanfont/headscale/pull/3682)

## Upgrade

Please follow the steps outlined in the [upgrade guide](https://headscale.net/stable/setup/upgrade/) to update your existing Headscale installation.

## Changelog

Every commit since 0.29.8: https://github.com/juanfont/headscale/compare/v0.29.8...v0.30.0-alpha.1


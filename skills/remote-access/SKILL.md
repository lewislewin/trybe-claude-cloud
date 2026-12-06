---
name: remote-access
description: Let Lewis into this cloud session from his own machine by putting it on his tailnet with Tailscale, so he can SSH in, attach Rex or another terminal client, or open a port (a dev server, the staff app) in his browser. Use when he asks to "let me in", "give me SSH", "connect Rex", "port forward", "open this on my machine", "tunnel" or "put this session on Tailscale". Never start it on your own initiative.
---

# remote-access: SSH and port forwarding into this session

A cloud session takes no inbound connections. `/home/user/trybe-claude-cloud/bin/remote-access`
gets around that by running Tailscale in userspace mode: tailscaled dials out through the
session's proxy, and the session joins Lewis's tailnet as its own device, with Tailscale SSH.

```bash
R=/home/user/trybe-claude-cloud/bin/remote-access
$R up                     # installs Tailscale if needed, prints LOGIN_URL=... (~10s)
$R wait                   # blocks until the login completes; run it in the background
$R status                 # name, tailnet IP, SSH command, anything forwarded
$R forward 5173           # share http://localhost:5173 at https://<name>.<tailnet>.ts.net
$R forward https+insecure://localhost:8443   # a local server with a self-signed cert
$R unforward              # stop sharing everything
$R down                   # leave the tailnet and stop Tailscale
```

## Letting Lewis in

1. Run `$R up`. Give Lewis the `LOGIN_URL` as a link and tell him which device name it adds.
   Logging in there approves the device. Never open the URL or log in yourself.
2. Run `$R wait` in the background (`run_in_background`) so you hear when he has logged in,
   then end your turn. Don't poll.
3. When it reports `state: Running`, give him the `ssh root@<name>` line from `status`.
   Whether that works is up to the `ssh` rules in his tailnet policy. If SSH is refused, tell
   him to allow his user to reach this device as `root`; don't change anything yourself.

With `TS_AUTHKEY` set on the environment, `up` joins straight away with no login URL. It should
be an ephemeral, tagged key, so containers that are thrown away leave the tailnet by themselves.
Never ask for the key in chat, print it, or write it to a file.

## Opening a port

- A plain local HTTP server (Vite, a Rust mock, a report): `$R forward <port>`, then give him the
  `https://….ts.net` URL from `status`. It is only reachable from his tailnet. Never use
  `tailscale funnel`, which makes it public.
- The staff app is served by hostname (`app.trybe.test:8888`, `api.trybe.test`, and auth's
  login redirects), so a `.ts.net` URL breaks its login. Use an SSH tunnel instead:
  `ssh -L 8888:localhost:8888 -L 443:localhost:443 root@<name>`, with `app.trybe.test`,
  `api.trybe.test` and `auth.trybe.test` pointed at `127.0.0.1` in his `/etc/hosts`.
  Binding 443 locally needs `sudo` on his Mac. Say this route hasn't been tested yet.

## Rex and other clients

Rex connects to a Rex Server over SSH or Tailscale. Once the session is on the tailnet, Rex can
attach with the same `ssh root@<name>` target. Rex Server itself isn't installed here: install it
only from install instructions Lewis gives you, and tell him if it fails.

## Ending it

Run `$R down` when Lewis says he's done, and before you finish a session where you started it,
unless he asked to keep it up. Without a `TS_AUTHKEY`, the device logs in as a normal machine and
stays listed in his admin console after the container is gone: tell him to remove it there if
`down` didn't run. Say in your final message whether the session is still on the tailnet.

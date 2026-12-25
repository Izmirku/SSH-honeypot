# SSH Honeypots

A honeypot is a fake server that records what visitors do. I'm building three versions in Python to learn about networking and security.

| Version | What it does | Status |
|---|---|---|
| Banner | Sends an SSH greeting and logs the reply | Done |
| Low interaction | Logs usernames and passwords, rejects every login | Done |
| Medium interaction | Offers a fake shell | Planned |

Both versions need Python 3.10 or newer. The commands below are for Linux and Mac.

## Banner honeypot

When someone connects, it sends them an SSH greeting. It logs the time, their IP address and port, and the first data they send (up to 1024 bytes), then hangs up.

### How to run

```bash
cd ssh-honeypots/banner
python3 banner_honeypot.py
```

Then, in a second terminal:

```bash
ssh -p 2222 test@127.0.0.1
```

### Example log

```
Time: 2026-12-24 23:13:35.087704 connection from 127.0.0.1 on port 54846 sent : b'SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.20\r\n'
Time: 2026-12-24 23:13:37.278256 connection from 127.0.0.1 on port 47102 sent : b'GET / HTTP/1.1\r\nHost: 127.0.0.1:2222\r\nUser-Agent: curl/8.5.0\r\nAccept: */*\r\n\r\n'
```

### Limitations

- It can't log usernames or passwords, because it hangs up before the login step.
- It handles one visitor at a time, so a silent visitor can block others for up to 5 seconds.

## Low-interaction honeypot

It runs a real SSH server with its own host key, using the Paramiko library. When someone connects, it asks for a password, logs the time, IP address, username and password, and rejects every login.

Programs that don't speak SSH, like `curl`, get an error, and only their visit is logged.

### How to run

```bash
cd ssh-honeypots/low-interaction
python3 -m venv .venv
source .venv/bin/activate
pip install paramiko
python3 honeypot.py
```

The first run creates a host key in a file called `host_key`. Keep that file private.

Then, in a second terminal, log in with a made-up password:

```bash
ssh -p 2222 test@127.0.0.1
```

### Example log

```
Time 2026-12-25 10:03:36.250219 : 127.0.0.1, test, 'hello'
Time 2026-12-25 10:03:39.268240 : 127.0.0.1, test, '123456'
```

### Limitations

- It handles one visitor at a time, so one person can block others for up to 30 seconds.
- Nobody can log in, so it never shows what an attacker would do next.
- Its greeting names Paramiko, so an attacker can tell it isn't a normal SSH server.

## Safety

Both versions only listen on 127.0.0.1, so other computers can't reach them. Don't expose them to the internet without isolating them first.

The logs can contain real passwords, so never share or upload them.
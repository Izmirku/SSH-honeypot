
# SSH Honeypots

A honeypot is a fake server that records what visitors do. I'm building three versions in Python to learn about networking and security.

| Version | What it does | Status |
|---|---|---|
| Banner | Sends an SSH greeting and logs the reply | Done |
| Low interaction | Logs usernames and passwords, rejects every login | Planned |
| Medium interaction | Offers a fake shell | Planned |

## Banner honeypot

When someone connects, it sends them an SSH greeting. It logs the time, their IP address and port, and the first data they send (up to 1024 bytes), then hangs up.

### How to run

Needs Python 3.10 or newer.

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
banner version:
- It can't log usernames or passwords, because it hangs up before the login step.
- It handles one visitor at a time, so a silent visitor can block others for up to 5 seconds.

## Safety

This only listens on 127.0.0.1, so other computers can't reach it. Don't expose it to the internet without isolating it first.

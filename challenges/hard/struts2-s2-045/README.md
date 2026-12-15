# Vulnerable Struts Apps — Equifax Replay

**Category:** Web
**Difficulty:** Hard
**CVE:** CVE-2017-5638 (Apache Struts2 S2-045)

## Scenario

A legacy internal tool still runs on an old, unpatched version of Apache
Struts2 — the exact flaw that let attackers breach Equifax's systems in 2017,
exposing the personal data of 147 million people. The tool is still reachable,
and nobody ever got around to patching it.

Find a way to execute arbitrary commands on the server and retrieve the flag
at `/tmp/flag.txt`.

## Target

```
http://<host>:8082/index.action
```

## Vulnerability

Struts2 evaluates certain values as OGNL (Object-Graph Navigation Language)
expressions. A malformed `Content-Type` header can smuggle a full OGNL
expression that the framework evaluates as code, leading to unauthenticated
remote code execution.

## Deployment (organizer only)

```bash
docker run -d -p 8082:8080 --name ctf-struts2 jrrdev/cve-2017-5638:latest
docker exec ctf-struts2 sh -c "echo flag{struts2_s2_045_cve_2017_5638_equifax} > /tmp/flag.txt"
```

## Flag format

`flag{...}`
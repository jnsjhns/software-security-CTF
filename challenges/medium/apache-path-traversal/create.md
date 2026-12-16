# Challenge Creation Notes

## The idea

The internal archive portal was recently migrated to Apache 2.4.49. Its story
encourages participants to investigate the legacy `/icons/` alias and learn
how URL mappings, filesystem paths, and encoded path segments interact.

## How it is put together

- `web/` contains the portal; `apache/httpd.conf` configures the document root
  and `/icons/` alias.
- `Dockerfile` builds the vulnerable service and places the synthetic flag
  outside the public web root. The alias guides the investigation but is not
  required by the underlying vulnerability.
- `docker-compose.yml` runs the service on `127.0.0.1:8080`; `hints.md` and
  `solution.md` guide and explain the intended solve.

## Safe distribution

This repository includes the flag file, so do not distribute the full source
checkout. Provide a prebuilt image and participant files without the flag.
Keep the challenge isolated and bound to localhost.

# SensorNet Status Page

**Category:** Web
**Difficulty:** Medium
**CVE:** CVE-2014-6271 (Shellshock)

## Scenario

SensorNet, a small IoT startup, exposes a status page for one of its temperature
sensors through a legacy CGI script running on Apache. The script just prints a
"Status: OK" message... but the server was never patched after 2014.

Find a way to read `/opt/sensornet/flag.txt` without ever logging into the server.

## Target

Once deployed, the challenge is reachable at:
```
http://<host>:8081/cgi-bin/sensor_status.cgi
```

## Deployment

```bash
docker build -t ctf-web-shellshock .
docker run -d -p 8081:80 --name ctf-shellshock ctf-web-shellshock
```

## Flag format

`flag{...}`
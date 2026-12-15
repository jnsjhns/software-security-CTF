# How to Solve: Apache Path Traversal

> **Spoiler:** This challenge is based on CVE-2021-41773, a path traversal
> vulnerability affecting Apache HTTP Server 2.4.49.

## Objective

Retrieve the flag stored outside of the web server's document root.

## Steps

1. Start the challenge locally and open the website in your browser or with
   `curl`.

2. Inspect the challenge files, especially the `Dockerfile` and the Apache
   configuration. You will notice that the web server uses Apache HTTP Server
   2.4.49 and that the public website is served from
   `/usr/local/apache2/htdocs`.

3. Look for additional URL paths or aliases that are exposed by the server.
   A legacy static-asset endpoint may be a useful starting point.

4. Investigate how the server handles unusual URL encodings. In particular,
   encoded dot segments can behave differently from normal `../` sequences.

5. Use a path traversal payload to move from the exposed alias directory to
   the location of the flag file.

6. Retrieve the flag with `curl`:

   ```bash
   curl --path-as-is "http://localhost:8080/icons/.%2e/.%2e/.%2e/.%2e/flag/flag.txt"
   ```

7. The response contains the flag.

## Explanation

CVE-2021-41773 is caused by a flaw in the path normalization of Apache HTTP
Server 2.4.49. An attacker can use specially encoded path segments to access
files outside the directories configured through `Alias`-like directives.

In this challenge, the flag is intentionally stored outside the document root.
Because the affected Apache version mishandles the encoded traversal sequence,
a request through the exposed static-asset alias can reach the flag file.

The `--path-as-is` option prevents `curl` from normalizing the URL before
sending it. This is required because the vulnerability relies on the raw,
encoded path being processed by the server.

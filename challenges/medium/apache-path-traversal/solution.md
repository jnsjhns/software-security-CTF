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

3. In `apache/httpd.conf`, find the static-asset mapping:
   `Alias /icons/ "/usr/local/apache2/icons/"`. This means a request whose URL
   begins with `/icons/` is served from `/usr/local/apache2/icons/`. It is an
   exposed entry point into the filesystem, separate from the public document
   root.

4. Investigate how the server handles unusual URL encodings. In particular,
   encoded dot segments can behave differently from normal `../` sequences.

5. The `Dockerfile` shows that the flag is copied to `/flag/flag.txt`. Starting
   at `/usr/local/apache2/icons/`, four parent-directory segments lead to the
   filesystem root: `icons` → `apache2` → `usr` → `local` → `/`. From there,
   append `flag/flag.txt`.

6. Retrieve the flag with `curl`:

   ```bash
   curl --path-as-is "http://localhost:8080/icons/.%2e/.%2e/.%2e/.%2e/flag/flag.txt"
   ```

7. The response contains the flag.

## Explanation

CVE-2021-41773 is caused by a flaw in the path normalization of Apache HTTP
Server 2.4.49. In this challenge, `/icons/` is the useful URL prefix because
the `Alias` directive maps it to the filesystem directory
`/usr/local/apache2/icons/`. The request starts from that mapped directory;
`/icons/` is not itself the flag location.

The `Dockerfile` places the flag at `/flag/flag.txt`. Each `.%2e` segment is
decoded by the vulnerable server as `..`, moving up one directory from the
alias target. Four such segments move from `/usr/local/apache2/icons/` to the
filesystem root, after which `flag/flag.txt` addresses the flag. The
`<Directory>` rule for `/icons/` makes the alias accessible; the vulnerable
path normalization is what lets the request continue outside its intended
directory.

The `/icons/` alias is the intended and documented starting point, but it is
not a requirement of CVE-2021-41773 itself. The vulnerable path handling can
also affect other URL paths, depending on how they map to the filesystem and
which access rules apply. This challenge uses `/icons/` to give participants a
clear route to investigate; the broad `<Directory />` access rule means the
configuration does not guarantee that it is the only possible route.

The `--path-as-is` option prevents `curl` from normalizing the URL before
sending it. This is required because the vulnerability relies on the raw,
encoded path being processed by the server.

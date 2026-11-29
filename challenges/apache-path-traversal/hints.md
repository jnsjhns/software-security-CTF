# Hints: Apache Path Traversal

## Hint 1

The portal mentions that it was migrated to an older Apache version. Check the
Apache version used by the challenge and read the server configuration.

Pay attention to the URL paths that are mapped to directories outside the
public web root.

## Hint 2

One exposed URL path is mapped to a directory outside the document root. Check
which access rules apply to this directory and to its parent directories.

A directory can be reachable through an alias, but its contents may still be
restricted by Apache's access-control configuration.

## Hint 3

The affected Apache version mishandles certain encoded dot segments in URLs.

Try requesting a file through the exposed static-asset alias and use encoded
dot segments instead of normal `../` sequences to traverse upwards. The flag
is stored outside the public web root.
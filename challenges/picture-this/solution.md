# Picture This - Solution

```bash
apt install -y fcrackzip unzip binwalk

cd /challenge

file pict1.png
binwalk pict1.png

unzip pict1.png
```

Das angehängte ZIP enthält direkt `stage2.zip` und die Wordlist
`24-08-11_list-1000.txt`.

## Password knacken

```bash
fcrackzip -u -D -p 24-08-11_list-1000.txt stage2.zip
```

Gefundenes Passwort: `fenetre`

## Flag extrahieren

```bash
unzip -P fenetre stage2.zip
cat flag.txt
```

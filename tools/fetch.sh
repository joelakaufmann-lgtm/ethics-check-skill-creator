#!/bin/bash
# usage: fetch_seq.sh <outdir> <url-template with %d> <start> <end> [delay]
out="$1"; tpl="$2"; a="$3"; b="$4"; d="${5:-0.4}"
UA="Mozilla/5.0 (compatible; research-client)"
for i in $(seq "$a" "$b"); do
  f="$out/$i.html"; [ -s "$f" ] && continue
  url=$(printf "$tpl" "$i")
  code=$(curl -s -L -m 40 -A "$UA" -o "$f" -w '%{http_code}' "$url")
  if [ "$code" != "200" ]; then echo "$i $code" >> "$out/_errors.txt"; rm -f "$f"; fi
  sleep "$d"
done
echo done > "$out/_done"

# Day 2: Pipes, redirection and text processing

## Redirection
- `cmd > file` overwrite, `cmd >> file` append
- `cmd 2> err.txt` errors only, `cmd > all.txt 2>&1` both together
- `cmd 2>/dev/null` hide errors

## Pipes and basics
- `cmd1 | cmd2` output of cmd1 becomes input of cmd2
- `echo hi | tee file` print and save
- `head -n 3`, `tail -n 3`, `tail -f file`, `wc -l`

## Search and parse
- `grep -n "POST" access.log` search text, show line numbers
- `grep -c`, `grep -v`, `grep -i`, `grep -E "a|b"`
- `awk '{print $1}' access.log` print column 1
- `awk '$4 == 500' access.log` filter on a column
- `awk '{s+=$6} END {print s/NR}' access.log` average of a column
- `sed 's/old/new/g' file` replace (`-i` edits in place, use on a copy)
- `find . -name "*.log"` find files by name

## Pattern I will reuse (rank by frequency)
```bash
awk '{print $1}' access.log | sort | uniq -c | sort -nr | head -5
```

## Slowest requests
```bash
sort -k6 -nr access.log | head -3 | awk '{print $3, $6}'
```

## Remember
- `find` searches files, `grep` searches inside files.
- Flags differ per command: `-n` is line numbers in grep, numeric in sort.
- `uniq` needs sorted input.
- `sort -n` for numbers, otherwise 95 ranks above 2100.

## Questions
-

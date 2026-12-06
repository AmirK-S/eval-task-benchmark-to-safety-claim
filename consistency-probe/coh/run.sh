#!/bin/zsh
cd "$(dirname "$0")"
for k in I B IgB IgN IaB; do for t in 1 2 3; do echo "$k $t"; done; done | xargs -P 5 -L 1 zsh -c 'f=brut/sol-$0-t$1.md; [ -s $f ] || codex exec --skip-git-repo-check --ephemeral -s read-only -m gpt-6.1-sol -C /private/tmp/claude-501/vide -o "$PWD/$f" "$(cat q-$0.txt)" < /dev/null > /dev/null 2>&1'
grep -H "ESTIMATE" brut/sol-*.md

#!/bin/zsh
# Claude Setup Kit — health watcher (v1f, 2026-11-26)
# v1f: Ollama probe removed (port 11434 no longer polled); local model server = mlx_lm.server (process + optional port).
# Writes <POSTOFFICE>/_HEALTH/health.json every run. Read-only on the system; writes one file.
# Install: /kit-setup does it; by hand see health-watcher.plist. Runs as the user whose Claude is linked.
set -u
POSTOFFICE="${KIT_POSTOFFICE:-$HOME/Documents/00 - CLAUDE PROJECTS/POSTOFFICE}"
[ -d "$POSTOFFICE" ] || { echo "POSTOFFICE missing: $POSTOFFICE" >&2; exit 1; }
OUT="$POSTOFFICE/_HEALTH"; mkdir -p "$OUT"
now=$(date -u +%Y-%m-%dT%H:%M:%SZ)
user=$(whoami)
os=$(sw_vers -productVersion 2>/dev/null)
up=$(sysctl -n kern.boottime 2>/dev/null | sed -E 's/.*sec = ([0-9]+).*/\1/')
uptime_h=$(( ( $(date +%s) - ${up:-0} ) / 3600 ))
# disk (root volume)
disk_avail_gb=$(df -g / | awk 'NR==2{print $4}')
disk_pct=$(df / | awk 'NR==2{gsub("%","",$5);print $5}')
# memory pressure (free+inactive pages)
pagesize=$(sysctl -n hw.pagesize); vm=$(vm_stat)
free=$(echo "$vm" | awk '/Pages free/{gsub("\\.","",$3);print $3}'); inact=$(echo "$vm" | awk '/Pages inactive/{gsub("\\.","",$3);print $3}')
mem_free_gb=$(( (free + inact) * pagesize / 1073741824 ))
swap_used=$(sysctl -n vm.swapusage | sed -nE 's/.*used = ([0-9.]+)M.*/\1/p'); [ -z "$swap_used" ] && swap_used=null
# power
power=$(pmset -g batt 2>/dev/null | head -1 | sed -E "s/.*'(.*)'.*/\1/")
batt=$(pmset -g batt 2>/dev/null | grep -Eo '[0-9]+%' | head -1)
# iCloud placeholders (files not downloaded) inside the projects root only — count, no names
icloud_pending=$(find "$POSTOFFICE/.." -maxdepth 4 -name '.*.icloud' 2>/dev/null | wc -l | tr -d ' ')
# tailscale (if present)
ts="absent"; if command -v tailscale >/dev/null; then ts=$(tailscale status --json 2>/dev/null | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d["BackendState"])' 2>/dev/null || echo unknown); fi
# Time Machine last backup
if tm=$(tmutil latestbackup 2>/dev/null); then tm_date=${tm##*/}; [ -z "$tm_date" ] && tm_date="none"; else tm_date="unknown (no FDA)"; fi
# Claude desktop running?
claude=$(pgrep -x Claude >/dev/null && echo running || echo not-running)
# Local model server (optional): mlx_lm.server. Port from $KIT_MLX_PORT or MLX_PORT= in the conf file; no port = process check only.
MLX_CONF="${KIT_MLX_CONF:-$HOME/.claude-kit/mlx/server.conf}"
mlx_port="${KIT_MLX_PORT:-}"; [ -z "$mlx_port" ] && [ -f "$MLX_CONF" ] && mlx_port=$(sed -nE 's/^MLX_PORT=([0-9]+).*/\1/p' "$MLX_CONF" | head -1)
case "$mlx_port" in *[!0-9]*) mlx_port="";; esac
# pgrep -f can also match other command lines naming mlx_lm.server (e.g. tail of its log); accepted for a status hint.
mlx_proc=$(pgrep -f 'mlx_lm[. ]server' >/dev/null && echo running || echo not-running)
if [ -n "$mlx_port" ]; then mlx_http=$(curl -sf -m 2 "http://127.0.0.1:$mlx_port/v1/models" >/dev/null 2>&1 && echo '"up"' || echo '"down"'); mlx_port_json=$mlx_port; else mlx_http=null; mlx_port_json=null; fi
# last log line of POSTOFFICE
last_log=$(tail -1 "$POSTOFFICE/000_ACTIVITY_LOG.txt" 2>/dev/null | cut -c1-16)
cat > "$OUT/health.json.tmp" <<JSON
{
  "written_at": "$now",
  "user": "$user", "macos": "$os", "uptime_h": $uptime_h,
  "disk_avail_gb": ${disk_avail_gb:-null}, "disk_used_pct": ${disk_pct:-null},
  "mem_free_gb": $mem_free_gb, "swap_used_mb": $swap_used,
  "power": "$power", "battery": "${batt:-n/a}",
  "icloud_pending_files": $icloud_pending,
  "tailscale": "$ts", "time_machine_last": "$tm_date",
  "claude_desktop": "$claude", "ollama": "removed",
  "local_llm": {"server": "mlx_lm.server", "process": "$mlx_proc", "port": $mlx_port_json, "http": $mlx_http},
  "postoffice_last_log": "$last_log",
  "schema": "kit-health-3", "watcher_version": "v1f"
}
JSON
mv -f "$OUT/health.json.tmp" "$OUT/health.json"

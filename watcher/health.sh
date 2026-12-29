#!/bin/zsh -f
# AI Setup Kit health watcher, script v1l · kit v3 (28 Dec 2026)
# Rule: a check that could not look never reads as fine. Each of the 12 checks ends as done, or is named in
# "could_not_check" with the reason; a value that was not read is null. Schema kit-health-4, read by skills/check/SKILL.md.
# Reads only, and writes one file: <POSTOFFICE>/_HEALTH/health.json. If it cannot write it: exit 1, the old report stays and goes stale.
# health.sh --print shows the report on screen and writes nothing.
# Install: /kit-setup does it; by hand see health-watcher.plist. Runs as the user whose Claude is linked.
set -u
export LC_ALL=C
POSTOFFICE="${KIT_POSTOFFICE:-$HOME/Documents/00 - CLAUDE PROJECTS/POSTOFFICE}"
case "${POSTOFFICE}" in ?*/) POSTOFFICE=${POSTOFFICE%/};; esac      # a slash at the end would hide its name from check 7
PRINT=no; [ "${1:-}" = "--print" ] && PRINT=yes
fail(){ echo "health.sh: $1; report not written" >&2; exit 1; }
[ -d "${POSTOFFICE}" ] || fail "POSTOFFICE missing: ${POSTOFFICE}"
OUT="${POSTOFFICE}/_HEALTH"
[ "${PRINT}" = yes ] || mkdir -p "${OUT}" || fail "cannot create ${OUT}"
OF=12; checked=0; missed=""; sep=""
ok(){ checked=$((checked + 1)); }
miss(){ missed="${missed}${sep}{\"check\": \"$1\", \"why\": \"$2\"}"; sep=", "; }        # $1 and $2 are fixed texts from this file
is_int(){ case "${1:-}" in ''|*[!0-9]*) return 1;; *) return 0;; esac; }
clean(){ printf '%s' "${1:-}" | tr -cd 'A-Za-z0-9 ._:/%-' | cut -c1-40; }               # nothing here can break the JSON
q(){ if [ -n "${1:-}" ]; then printf '"%s"' "$(clean "$1")"; else printf 'null'; fi; }
# lim <seconds> <command>: one tool that hangs must not take the other checks with it. Killed = exit code 137.
lim(){ ls_=$1; shift; "$@" & lp=$!
  ( exec </dev/null >/dev/null 2>&1; sleep "${ls_}"; pkill -KILL -P "${lp}"; kill -KILL "${lp}" ) & lw=$!
  wait "${lp}" 2>/dev/null; lr=$?
  { kill -STOP "${lw}"; pkill -KILL -P "${lw}"; kill -KILL "${lw}"; wait "${lw}"; } >/dev/null 2>&1; return "${lr}"; }     # stop first, so that it leaves no sleep behind
# age in days of a YYYY-MM-DD date (empty = not a date)
today=$(date +%Y-%m-%d)
age(){ printf '%s %s\n' "${today}" "${1:-}" | awk '
  function dn(s, p,y,m){ split(s,p,"-"); y=p[1]+0; m=p[2]+0; if (m<3) {y--; m+=12}; return 365*y+int(y/4)-int(y/100)+int(y/400)+int((153*(m-3)+2)/5)+p[3] }
  $2 ~ /^[0-9][0-9][0-9][0-9]-[0-1][0-9]-[0-3][0-9]$/ { printf "%d", dn($1)-dn($2) }'; }

now=$(date -u +%Y-%m-%dT%H:%M:%SZ); epoch=$(date +%s)
case "${now}" in 20[0-9][0-9]-*Z) :;; *) fail "no usable clock";; esac
is_int "${epoch}" || fail "no usable clock"
os=$(lim 10 sw_vers -productVersion 2>/dev/null)
# Which Mac wrote this: a checksum of its name. The name itself is not stored, but someone who guesses it can confirm it. /check works out the same number.
name=$(lim 10 scutil --get LocalHostName 2>/dev/null); [ -n "${name}" ] || name=$(lim 10 hostname -s 2>/dev/null)
name=$(printf '%s' "${name}" | tr 'A-Z' 'a-z' | tr -cd 'a-z0-9'); mac_id=""
[ -n "${name}" ] && mac_id=$(printf '%s' "${name}" | cksum 2>/dev/null | cut -d' ' -f1)

# 1 uptime
uptime_h=null; up=$(lim 10 sysctl -n kern.boottime 2>/dev/null | sed -nE 's/^\{ sec = ([0-9]+),.*/\1/p')
if is_int "${up}" && [ "${up}" -gt 0 ] && [ "${up}" -le "${epoch}" ]; then uptime_h=$(( (epoch - up) / 3600 )); ok; else miss uptime "sysctl gave no usable boot time"; fi

# 2 disk: / and the disk that holds POSTOFFICE; the fuller one counts. Used % is worked out from size and free space, because
#   the "Capacity" column of / covers the small system volume only. If one of the two did not answer, the other one is still shown.
disk_avail_gb=null; disk_pct=null
d=$( { lim 10 df -kP /; lim 10 df -kP "${POSTOFFICE}"; } 2>/dev/null | awk '$2 ~ /^[0-9]+$/ && $4 ~ /^[0-9]+$/ && $2>0 && $4<=$2 {n++; p=($2-$4)*100/$2; r=int(p); if (r<p) r++; if (n==1 || r>w) {w=r; a=int($4/1048576)}} END{if (n) printf "%d %d %d", n, a, w}')
case "${d}" in ?*) disk_pct=${d##* }; d=${d% *}; disk_avail_gb=${d#* };; esac
case "${d}" in 2*) ok;; 1*) miss disk "only one of the two disks answered";; *) miss disk "df gave no usable size and free space";; esac

# 3 memory (free + inactive pages)
mem_free_gb=null; mem_total_gb=null; pagesize=$(lim 10 sysctl -n hw.pagesize 2>/dev/null); vm=$(lim 10 vm_stat 2>/dev/null); mt=$(lim 10 sysctl -n hw.memsize 2>/dev/null)
is_int "${mt}" && mem_total_gb=$(( mt / 1073741824 ))
free=$(printf '%s\n' "${vm}" | awk '/^Pages free/{gsub("\\.","",$3);print $3}'); inact=$(printf '%s\n' "${vm}" | awk '/^Pages inactive/{gsub("\\.","",$3);print $3}')
if is_int "${pagesize}" && is_int "${free}" && is_int "${inact}" && [ "${pagesize}" -gt 0 ]; then mem_free_gb=$(( (free + inact) * pagesize / 1073741824 )); ok; else miss memory "vm_stat or sysctl gave no usable page counts"; fi

# 4 swap
swap_used=$(lim 10 sysctl -n vm.swapusage 2>/dev/null | sed -nE 's/.*used = ([0-9]+)([.,][0-9]+)?M.*/\1/p')
if is_int "${swap_used}"; then ok; else swap_used=null; miss swap "sysctl gave no usable swap figure"; fi

# 5 power, 6 battery
pm=$(lim 10 pmset -g batt 2>/dev/null); power=$(printf '%s\n' "${pm}" | sed -nE "s/^Now drawing from '([A-Za-z ]+)'.*/\1/p" | head -1)
if [ -n "${power}" ]; then ok; else miss power "pmset did not name a power source"; fi
batt=$(printf '%s\n' "${pm}" | grep InternalBattery | grep -Eo '[0-9]+%' | head -1)
if [ -n "${batt}" ]; then ok; elif [ -n "${power}" ]; then case "${pm}" in *InternalBattery*) miss battery "pmset lists a battery but no charge";; *) batt="none"; ok;; esac; else miss battery "pmset gave no answer"; fi

# 7 iCloud: files that are in the cloud and not on this Mac, in the whole projects root (count, no names).
#   Up to macOS 13 they are placeholders named .<name>.icloud; from macOS 14 they keep their name and carry the dataless flag (0x40000000).
#   A link to a folder outside the root is not followed, so it makes this check incomplete. A second try covers files that vanish during the search.
icloud_pending=null; icloud_seen=null; ROOT="$(dirname "${POSTOFFICE}")/"
for try in 1 2; do ic_why=""
  ph=$(lim 60 find "${ROOT}" -name '.*.icloud' 2>/dev/null); ic1=$?
  fl=$(lim 60 find "${ROOT}" -exec stat -f '%f' {} + 2>/dev/null); ic2=$?
  case "${ic1} ${ic2}" in "0 0") break;; *137*) ic_why="the search did not finish in 60 s; a count shown here is a minimum"; break;; *) ic_why="part of the projects folder could not be read; a count shown here is a minimum";; esac
done
if [ -z "${ic_why}" ]; then
  far=$(lim 30 find "${ROOT}" -type l -exec sh -c 'r=$(cd -P -- "$1" && pwd -P) || { echo x; exit; }; shift
    for l; do [ -d "$l" ] || continue; t=$(cd -P -- "$l" 2>/dev/null && pwd -P) || { echo x; exit; }; case "$t/" in "${r%/}"/*) ;; *) echo x; exit;; esac; done' sh "${ROOT}" {} + 2>/dev/null) || far=x
  [ -n "${far}" ] && ic_why="a linked folder outside the projects folder was not searched; a count shown here is a minimum"
fi
ic=$(printf '%s\n--\n%s\n' "${fl}" "${ph}" | awk '$0=="--"{b=1;next} !b{ if ($0 ~ /^[0-9]+$/) {n++; if (int($0/1073741824)%2==1) c++} else if ($0!="") bad=1 } b && $0!=""{c++} END{ if (n>0 && !bad) printf "%d %d", c, n }')
if [ -n "${ic}" ]; then icloud_seen=${ic#* }; [ "${ic% *}" -gt 0 ] && icloud_pending=${ic% *}; fi

#   Of those, the ones an agent must open: messages in the IN folders of POSTOFFICE, and every activity log, in POSTOFFICE and in the project folders
#   (not in 00 ARCHIVE or _to_delete of a project). Only these are a warning in /check.
icloud_open=null
for try in 1 2; do
  po=$(lim 30 sh -c 'cd -- "$1" && exec find . \( -path "*/IN/*" -o -name 000_ACTIVITY_LOG.txt \) -exec stat -f "%f" {} +' sh "${POSTOFFICE}" 2>/dev/null); po1=$?
  pp=$(lim 30 sh -c 'cd -- "$1" && exec find . \( -path "*/IN/*" -o -name .000_ACTIVITY_LOG.txt.icloud \) -name ".*.icloud"' sh "${POSTOFFICE}" 2>/dev/null); po2=$?
  lo=$(lim 60 sh -c 'cd -- "$1" && exec find . \( -path "./$2" -o -name "00 ARCHIVE" -o -name _to_delete \) -prune -o -name 000_ACTIVITY_LOG.txt -exec stat -f "%f" {} +' sh "${ROOT}" "${POSTOFFICE##*/}" 2>/dev/null); po3=$?
  lp_=$(lim 60 sh -c 'cd -- "$1" && exec find . \( -path "./$2" -o -name "00 ARCHIVE" -o -name _to_delete \) -prune -o -name .000_ACTIVITY_LOG.txt.icloud -print' sh "${ROOT}" "${POSTOFFICE##*/}" 2>/dev/null); po4=$?
  case "${po1} ${po2} ${po3} ${po4}" in "0 0 0 0"|*137*) break;; esac
done
[ "${po1} ${po2} ${po3} ${po4}" = "0 0 0 0" ] && icloud_open=$(printf '%s\n%s\n--\n%s\n%s\n' "${po}" "${lo}" "${pp}" "${lp_}" | awk '$0=="--"{b=1;next} !b{ if ($0 ~ /^[0-9]+$/) {if (int($0/1073741824)%2==1) c++} else if ($0!="") bad=1 } b && $0!=""{c++} END{ if (!bad) printf "%d", c }')
is_int "${icloud_open}" || { icloud_open=null; [ -n "${ic_why}" ] || ic_why="the messages and logs could not be looked at"; }
if [ -n "${ic}" ] && [ -z "${ic_why}" ]; then icloud_pending=${ic% *}; ok; else miss icloud "${ic_why:-the file flags could not be read}"; fi

# 8 VPN (tailscale). launchd gives this job a short PATH, so the usual install places are tried too.
vpn_bin=""; ts="not-found"
if command -v tailscale >/dev/null 2>&1; then vpn_bin=tailscale; else for p in /opt/homebrew/bin/tailscale /usr/local/bin/tailscale /Applications/Tailscale.app/Contents/MacOS/Tailscale; do [ -z "${vpn_bin}" ] && [ -x "${p}" ] && vpn_bin="${p}"; done; fi
if [ -n "${vpn_bin}" ]; then
  export TAILSCALE_BE_CLI=1
  tj=$(lim 10 "${vpn_bin}" status --json 2>/dev/null); ts=$(printf '%s\n' "${tj}" | sed -nE 's/^[[:space:]]*"BackendState"[[:space:]]*:[[:space:]]*"([A-Za-z]+)".*/\1/p' | head -1)
  on=$(printf '%s\n' "${tj}" | awk '/^[ \t]*"Peer"/{s=0} /^[ \t]*"Self"/{s=1} s && /"Online"[ \t]*:/{print (/true/ ? "yes" : "no"); exit}')
  if [ "${ts}" = Running ] && [ "${on}" = no ]; then ts="offline"; ok
  elif [ "${ts}" = Running ] && [ -z "${on}" ]; then miss vpn "tailscale runs, but did not say whether this Mac is online"
  elif [ -n "${ts}" ]; then ok; else ts="no-answer"; miss vpn "tailscale is installed but gave no state"; fi
else ok; fi

# 9 Time Machine. Apple's manual asks for root and Full Disk Access; the kit asks for neither, so "could not look" is the usual answer.
#   Asking for the latest backup makes macOS try to connect a backup disk that is not there. So it is asked only when the disk is already connected.
tm_date=""; tm_age=null
if ! command -v tmutil >/dev/null 2>&1; then miss time_machine "tmutil not found"
elif tmi=$(lim 10 tmutil destinationinfo 2>/dev/null); tmirc=$?; [ "${tmirc}" != 0 ]; then miss time_machine "tmutil gave no list of backup disks"
elif ! printf '%s\n' "${tmi}" | grep -qE '^Mount Point[[:space:]]*:[[:space:]]*/'; then miss time_machine "no backup disk is connected, or none is set up"
elif tm=$(lim 30 tmutil latestbackup 2>&1); tmrc=$?; [ "${tmrc}" = 0 ]; then
  if [ -z "${tm}" ]; then tm_date="none"; ok
  else tm_date=$(printf '%s\n' "${tm}" | sed -nE 's/.*([0-9]{4}-[0-9]{2}-[0-9]{2})-[0-9]{6}.*/\1/p' | tail -1); tm_age=$(age "${tm_date}")
    if [ -n "${tm_age}" ] && [ "${tm_age}" -ge -1 ]; then ok; else tm_date=""; tm_age=null; miss time_machine "tmutil answer holds no usable date"; fi
  fi
elif [ "${tmrc}" = 137 ]; then miss time_machine "tmutil did not answer in 30 s"
else case "${tm}" in *"Full Disk Access"*) miss time_machine "no Full Disk Access (the kit default)";; *) miss time_machine "tmutil failed: no backup set up, or no access";; esac; fi

# 10 Claude desktop. pgrep: 0 = found, 1 = not found, anything else = it could not look
running(){ lim 10 pgrep "$@" >/dev/null 2>&1; case $? in 0) echo running;; 1) echo not-running;; esac; }
uid=$(id -u 2>/dev/null); claude=""; is_int "${uid}" && claude=$(running -u "${uid}" -x Claude); if [ -n "${claude}" ]; then ok; else miss claude_desktop "pgrep could not run"; fi

# 11 Local model server (optional): mlx_lm.server. "configured" = $KIT_MLX_PORT or the conf file exists.
# pgrep -f can also match other command lines naming mlx_lm.server (e.g. tail of its log); accepted for a status hint.
MLX_CONF="${KIT_MLX_CONF:-$HOME/.claude-kit/mlx/server.conf}"; mlx_conf=false; mlx_http=""; mlx_port="${KIT_MLX_PORT:-}"; mlx_why=""
[ -n "${mlx_port}" ] && mlx_conf=true
if [ -e "${MLX_CONF}" ]; then mlx_conf=true
  [ -z "${mlx_port}" ] && { mlx_port=$(sed -nE "s/^[[:space:]]*(export[[:space:]]+)?MLX_PORT[[:space:]]*=[[:space:]]*[\"']?([0-9]+)[\"']?[[:space:]]*(#.*)?\$/\2/p" "${MLX_CONF}" 2>/dev/null | tail -1); }
else
  if [ -L "${MLX_CONF}" ]; then mlx_why="the settings file is a broken link"; fi
  c="${MLX_CONF%/*}"; while [ -n "${c}" ] && [ ! -e "${c}" ]; do c="${c%/*}"; done
  [ -n "${c}" ] && [ ! -x "${c}" ] && mlx_why="the settings folder could not be opened"
fi
mlx_port=$(printf '%s' "${mlx_port}" | sed 's/^0*//')
is_int "${mlx_port}" || { mlx_port=""; [ "${mlx_conf}" = true ] && mlx_why="set up, but no usable port in the settings"; }
mlx_proc=$(running -f 'mlx_lm[. ]server'); [ -z "${mlx_proc}" ] && mlx_why="pgrep could not run"
if [ -n "${mlx_port}" ]; then
  body=$(curl -q -s -f -m 2 --noproxy '*' "http://127.0.0.1:${mlx_port}/v1/models" 2>/dev/null); rc=$?
  case ${rc} in 0) case "${body}" in *'"data"'*) mlx_http=up;; *) mlx_http=wrong-answer;; esac;; 28) if [ "${mlx_proc}" = running ]; then mlx_why="the server runs but did not answer in 2 s"; else mlx_http=down; fi;; 7|22|52|56) mlx_http=down;; *) mlx_why="curl could not ask the server";; esac
fi
if [ -z "${mlx_why}" ]; then ok; else miss local_llm "${mlx_why}"; fi

# 12 POSTOFFICE activity log: newest line that starts with a YYYY-MM-DD date (not in the future). cat first: it fails if the log is only in iCloud.
LOG="${POSTOFFICE}/000_ACTIVITY_LOG.txt"; log_last=""; log_age=null
if [ ! -e "${LOG}" ]; then
  if ls "${POSTOFFICE}" >/dev/null 2>&1; then log_state=missing; ok; else log_state=unreadable; miss activity_log "the POSTOFFICE folder could not be listed"; fi
elif lim 10 cat "${LOG}" >/dev/null 2>&1 && l=$(lim 10 awk -v t="${today}" '{n++; sub(/^[^0-9A-Za-z]+/,""); s=substr($0,1,10); if (s ~ /^[0-9][0-9][0-9][0-9]-[0-1][0-9]-[0-3][0-9]$/ && s<=t && s>m) m=s} END{print (n>0 ? "lines" : "empty"), m}' "${LOG}" 2>/dev/null); then
  log_last=${l#* }
  if [ "${l% *}" = empty ]; then log_state=empty; ok; elif [ -n "${log_last}" ]; then log_state=ok; log_age=$(age "${log_last}"); ok; else log_state=no-date; miss activity_log "no line starts with a date"; fi
else log_state=unreadable; miss activity_log "the log could not be read"; fi

report(){ printf '%s\n' '{' \
"  \"written_at\": \"${now}\", \"mac_id\": $(q "${mac_id}")," \
"  \"macos\": $(q "${os}"), \"uptime_h\": ${uptime_h}," \
"  \"disk_avail_gb\": ${disk_avail_gb}, \"disk_used_pct\": ${disk_pct}," \
"  \"mem_free_gb\": ${mem_free_gb}, \"mem_total_gb\": ${mem_total_gb}, \"swap_used_mb\": ${swap_used}," \
"  \"power\": $(q "${power}"), \"battery\": $(q "${batt}")," \
"  \"icloud_pending_files\": ${icloud_pending}, \"icloud_items_looked_at\": ${icloud_seen}, \"icloud_pending_to_open\": ${icloud_open}," \
"  \"tailscale\": $(q "${ts}")," \
"  \"time_machine_last\": $(q "${tm_date}"), \"time_machine_age_days\": ${tm_age}," \
"  \"claude_desktop\": $(q "${claude}")," \
"  \"local_llm\": {\"server\": \"mlx_lm.server\", \"configured\": ${mlx_conf}, \"process\": $(q "${mlx_proc}"), \"port\": ${mlx_port:-null}, \"http\": $(q "${mlx_http}")}," \
"  \"activity_log\": {\"state\": $(q "${log_state}"), \"last_entry\": $(q "${log_last}"), \"age_days\": ${log_age}}," \
"  \"checks_expected\": ${OF}, \"checks_done\": ${checked}," \
"  \"could_not_check\": [${missed}]," \
'  "schema": "kit-health-4", "watcher_version": "v1l"' '}'; }
if [ "${PRINT}" = yes ]; then report; exit 0; fi
[ -d "${OUT}/health.json" ] && fail "health.json is a folder"
T="${OUT}/health.json.tmp"
{ [ -L "${OUT}" ] || [ -L "${T}" ]; } && fail "a link stands where the report should be"      # writing through it would change a file elsewhere
{ report > "${T}"; } 2>/dev/null || fail "cannot write ${T}"
[ "$(tail -1 "${T}" 2>/dev/null)" = "}" ] || fail "the new report is cut short"
mv -f "${T}" "${OUT}/health.json" || fail "cannot replace health.json"

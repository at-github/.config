#!/usr/bin/env bash
# Calendar window actions
#   calendar.sh toggle               open or close the calendar (click on the clock)
#   calendar.sh day DAY MONTH YEAR   a day was selected (MONTH counts from 0, like GTK)
#   calendar.sh open YYYYMMDD        show that date in Evolution's agenda
#   calendar.sh enter | leave        the pointer entered or left the clock or the calendar
#
# GTK also selects a day when the month changes (arrows), so the shown month is
# remembered: a selection in another month is only a navigation.
#
# The clock and the calendar touch: going from one to the other is a leave
# and an enter, run in parallel in any order. So the pointer is counted
# (+1 per enter, -1 per leave) and a leave closes the calendar only if the
# count is still 0 after CLOSE_DELAY.

state="${XDG_RUNTIME_DIR:-/tmp}/eww-calendar-month"
hover="${XDG_RUNTIME_DIR:-/tmp}/eww-calendar-hover"
CLOSE_DELAY=0.3

# Add $1 to the pointer count, one process at a time
count_hover() {
  (
    flock 9
    count=$(cat "$hover" 2>/dev/null)
    echo $((${count:-0} + $1)) >"$hover"
  ) 9>"$hover.lock"
}
calendar_title='^Agenda — Evolution$'

case "$1" in
  toggle)
    # The calendar always opens on the current month
    date +%Y-%m >"$state"
    # The pointer is on the clock: count reset, in case events were missed
    echo 1 >"$hover"
    eww open --toggle calendar
    ;;
  day)
    shown=$(printf '%04d-%02d' "$4" $(($3 + 1)))
    if [ "$shown" != "$(cat "$state" 2>/dev/null)" ]; then
      echo "$shown" >"$state"
      exit 0
    fi

    eww close calendar
    # eww kills click commands after 200ms: open the agenda detached
    setsid -f "$0" open "$(printf '%04d%02d%02d' "$4" $(($3 + 1)) "$2")" >/dev/null 2>&1
    ;;
  open)
    uri="calendar:///?startdate=$2"
    had_calendar=$(xdotool search --name "$calendar_title")
    # xdg-open waits for Evolution when it starts it
    setsid -f xdg-open "$uri" >/dev/null 2>&1
    # Without a calendar window, Evolution creates one and loses the date: send it again
    if [ -z "$had_calendar" ]; then
      for _ in $(seq 30); do
        xdotool search --name "$calendar_title" >/dev/null && break
        sleep 0.5
      done
      sleep 1
      setsid -f xdg-open "$uri" >/dev/null 2>&1
    fi
    ;;
  enter)
    count_hover 1
    ;;
  leave)
    count_hover -1
    # eww kills hover commands after 200ms: wait detached
    setsid -f "$0" close-if-outside >/dev/null 2>&1
    ;;
  close-if-outside)
    sleep "$CLOSE_DELAY"
    if [ "$(cat "$hover" 2>/dev/null)" -le 0 ]; then
      eww close calendar
    fi
    ;;
esac

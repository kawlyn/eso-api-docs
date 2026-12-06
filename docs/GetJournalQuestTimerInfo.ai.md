+++
title = "GetJournalQuestTimerInfo"
api_version = "101051"
category = "General"
+++

# GetJournalQuestTimerInfo

Retrieves the start time, end time, visibility, and pause state of a quest timer.

## Signature

```lua
GetJournalQuestTimerInfo(luaindex journalQuestIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timerStart | number | The start time of the timer. |
| timerEnd | number | The end time of the timer. |
| isVisible | bool | Whether the timer is currently visible. |
| isPaused | bool | Whether the timer is paused. |

## Example

```lua
local timerStart, timerEnd, isVisible, isPaused = GetJournalQuestTimerInfo(journalQuestIndex)

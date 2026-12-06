+++
title = "GetMaxPendingRumors"
api_version = "101051"
category = "General"
+++

# GetMaxPendingRumors

Returns the maximum number of pending rumors allowed in the quest journal.

## Signature

```lua
GetMaxPendingRumors()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxRumors | integer | The maximum number of pending rumors. |

## Example

```lua
local currentRumors = GetNumPendingRumors()
local maxRumors = GetMaxPendingRumors()
local text = zo_strformat(SI_QUEST_JOURNAL_RUMORS_CURRENT_MAX_RUMORS_KEYBOARD, currentRumors, maxRumors)

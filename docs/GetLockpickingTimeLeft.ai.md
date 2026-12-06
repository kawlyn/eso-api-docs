+++
title = "GetLockpickingTimeLeft"
api_version = "101051"
category = "General"
+++

# GetLockpickingTimeLeft

Returns the remaining time for the lockpicking minigame in milliseconds.

## Signature

```lua
GetLockpickingTimeLeft()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeLeftMs | integer | The remaining time for the lockpicking minigame in milliseconds. |

## Example

```lua
local durationS = GetLockpickingTimeLeft() / 1000 - bonusS

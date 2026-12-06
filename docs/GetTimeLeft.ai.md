+++
title = "GetTimeLeft"
api_version = "101051"
category = "General"
+++

# GetTimeLeft

Returns the time remaining for a timer or cooldown.

## Signature

```lua
GetTimeLeft()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| time | integer | The time remaining. |

## Example

```lua
local timeLeftOnPreviousCooldown = control.cooldown:GetTimeLeft()

+++
title = "StartCooldown"
api_version = "101051"
category = "General"
+++

# StartCooldown

Starts a cooldown visual on a control.

## Signature

```lua
StartCooldown(remain, duration, cooldownType, cooldownTimeType, drawLeadingEdge)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| remain | integer | The remaining time for the cooldown. |
| duration | integer | The total duration of the cooldown. |
| cooldownType | integer | The type of cooldown visual to draw. |
| cooldownTimeType | integer | The time type for the cooldown. |
| drawLeadingEdge | bool | Whether to draw the leading edge of the cooldown. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = GetControl("MyControl")
local remaining = 5
local duration = 10
control.cooldown:StartCooldown(remaining, duration, CD_TYPE_VERTICAL_REVEAL, CD_TIME_TYPE_TIME_UNTIL, true)

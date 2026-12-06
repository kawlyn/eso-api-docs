+++
title = "StartFixedCooldown"
api_version = "101051"
category = "General"
+++

# StartFixedCooldown

Initiates a fixed cooldown visual effect on a control, typically used for radial meters or progress bars.

## Signature

```lua
StartFixedCooldown(number percentComplete, integer cooldownType, integer cooldownTimeType, bool drawLeadingEdge)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| percentComplete | number | The percentage of the cooldown to display. |
| cooldownType | integer | The type of cooldown to display. |
| cooldownTimeType | integer | The time type for the cooldown. |
| drawLeadingEdge | bool | Whether to draw the leading edge of the cooldown. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local myControl = ...
myControl:StartFixedCooldown(0.5, CD_TYPE_RADIAL, CD_TIME_TYPE_TIME_REMAINING, false)

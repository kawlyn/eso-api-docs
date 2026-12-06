+++
title = "GetGamepadLevelUpTipDescription"
api_version = "101051"
category = "General"
+++

# GetGamepadLevelUpTipDescription

Returns the description text for a specific level in the gamepad level-up tip.

## Signature

```lua
GetGamepadLevelUpTipDescription(level)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to get the description for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tipOverview | string | The description text for the specified level. |

## Example

```lua
local description = GetGamepadLevelUpTipDescription(50)

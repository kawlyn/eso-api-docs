+++
title = "GetKeyboardLevelUpTipOverview"
api_version = "101051"
category = "General"
+++

# GetKeyboardLevelUpTipOverview

Returns the overview text for a specific level's keyboard level-up tip.

## Signature

```lua
GetKeyboardLevelUpTipOverview(level)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to retrieve the overview text for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tipOverview | string | The overview text string for the specified level. |

## Example

```lua
local overviewText = GetKeyboardLevelUpTipOverview(50)

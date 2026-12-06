+++
title = "GetKeyboardLevelUpTipDescription"
api_version = "101051"
category = "General"
+++

# GetKeyboardLevelUpTipDescription

Retrieves the description text associated with a given level for the keyboard level-up rewards interface.

## Signature

```lua
GetKeyboardLevelUpTipDescription(level)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level for which to retrieve the description text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tipOverview | string | The description text for the level-up tip. |

## Example

```lua
local descriptionText = GetKeyboardLevelUpTipDescription(50)

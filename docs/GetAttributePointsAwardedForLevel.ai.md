+++
title = "GetAttributePointsAwardedForLevel"
api_version = "101051"
category = "General"
+++

# GetAttributePointsAwardedForLevel

Returns the number of attribute points awarded for the specified level.

## Signature

```lua
GetAttributePointsAwardedForLevel(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to check for attribute points. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAttributePoints | integer | The number of attribute points awarded at the specified level. |

## Example

```lua
local attributePoints = GetAttributePointsAwardedForLevel(level)

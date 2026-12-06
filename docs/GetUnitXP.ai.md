+++
title = "GetUnitXP"
api_version = "101051"
category = "General"
+++

# GetUnitXP

Returns the experience points for the specified unit.

## Signature

```lua
GetUnitXP(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| exp | integer | The experience points. |

## Example

```lua
local currentXP = GetUnitXP("player")

+++
title = "GetUnitVeterancyRank"
api_version = "101051"
category = "General"
+++

# GetUnitVeterancyRank

Returns the veterancy rank index for the specified unit.

## Signature

```lua
GetUnitVeterancyRank(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| veterancyRank | luaindex | The veterancy rank index for the specified unit. |

## Example

```lua
local unitLevel = GetUnitVeterancyRank("player")

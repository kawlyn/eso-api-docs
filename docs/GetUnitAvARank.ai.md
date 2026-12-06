+++
title = "GetUnitAvARank"
api_version = "101051"
category = "General"
+++

# GetUnitAvARank

Returns the Alliance War rank and sub-rank for a specific unit.

## Signature

```lua
GetUnitAvARank(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The rank of the unit. |
| subRank | integer | The sub-rank of the unit. |

## Example

```lua
local unitTag = "player"
local rank, subRank = GetUnitAvARank(unitTag)
if rank ~= 0 then
    print("Alliance War Rank:", rank)
end

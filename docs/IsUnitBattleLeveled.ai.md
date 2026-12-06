+++
title = "IsUnitBattleLeveled"
api_version = "101051"
category = "General"
+++

# IsUnitBattleLeveled

Checks if the specified unit is battle leveled.

## Signature

```lua
IsUnitBattleLeveled(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBattleLeveled | bool | True if the unit is battle leveled, false otherwise. |

## Example

```lua
if IsUnitBattleLeveled("player") then
    -- Logic for battle leveled state
end

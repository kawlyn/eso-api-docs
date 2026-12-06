+++
title = "IsUnitGrouped"
api_version = "101051"
category = "Group & Instance"
+++

# IsUnitGrouped

Checks whether the specified unit is currently grouped with the player.

## Signature

```lua
IsUnitGrouped(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGrouped | bool | True if the unit is grouped, false otherwise. |

## Example

```lua
if IsUnitGrouped("player") then
    -- Logic to handle grouped state
end

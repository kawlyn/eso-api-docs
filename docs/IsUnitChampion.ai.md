+++
title = "IsUnitChampion"
api_version = "101051"
category = "General"
+++

# IsUnitChampion

Checks if the specified unit is a champion.

## Signature

```lua
IsUnitChampion(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isChampion | bool | True if the unit is a champion, false otherwise. |

## Example

```lua
if IsUnitChampion("player") then
    -- Logic for champion units
end

+++
title = "IsUnitMonster"
api_version = "101051"
category = "General"
+++

# IsUnitMonster

Checks if the specified unit is a monster.

## Signature

```lua
IsUnitMonster(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isMonster | bool | True if the unit is a monster, otherwise false. |

## Example

```lua
if IsUnitMonster("player") then
    print("Player is a monster")
end

+++
title = "IsUnitPlayer"
api_version = "101051"
category = "General"
+++

# IsUnitPlayer

Checks if the specified unit is the player character.

## Signature

```lua
IsUnitPlayer(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlayer | bool | True if the unit is the player, false otherwise. |

## Example

```lua
local unitTag = "player"
if IsUnitPlayer(unitTag) then
    print("Unit is the player.")
end

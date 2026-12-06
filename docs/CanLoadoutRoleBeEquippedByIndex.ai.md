+++
title = "CanLoadoutRoleBeEquippedByIndex"
api_version = "101051"
category = "General"
+++

# CanLoadoutRoleBeEquippedByIndex

Checks if a loadout role can be equipped at a specific index.

## Signature

```lua
CanLoadoutRoleBeEquippedByIndex(index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the loadout role to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | VengeanceActionResult | A result indicating if the loadout role can be equipped. |

## Example

```lua
local canEquipResult = CanLoadoutRoleBeEquippedByIndex(loadoutIndex)
if canEquipResult == VENGEANCE_ACTION_RESULT_SUCCESS then
    -- Equip the role
end

+++
title = "IsLoadoutRoleEquippedAtIndex"
api_version = "101051"
category = "General"
+++

# IsLoadoutRoleEquippedAtIndex

Checks if the role at the specified loadout index is currently equipped.

## Signature

```lua
IsLoadoutRoleEquippedAtIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the loadout role to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEquipped | bool | True if the role is equipped, false otherwise. |

## Example

```lua
local isEquipped = IsLoadoutRoleEquippedAtIndex(loadoutIndex)
control.isEquippedIndicator:SetHidden(not isEquipped)

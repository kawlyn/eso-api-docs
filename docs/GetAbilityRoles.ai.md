+++
title = "GetAbilityRoles"
api_version = "101051"
category = "General"
+++

# GetAbilityRoles

Retrieves the role types (Tank, Healer, Damage) associated with a specific ability ID.

## Signature

```lua
GetAbilityRoles(abilityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isTankRoleAbility | bool | True if the ability is a Tank role ability. |
| isHealerRoleAbility | bool | True if the ability is a Healer role ability. |
| isDamageRoleAbility | bool | True if the ability is a Damage role ability. |

## Example

```lua
local isTankRole, isHealerRole, isDamageRole = GetAbilityRoles(abilityId)
if isTankRole then
    table.insert(g_roleIconTable, TANK_ROLE_ICON)
end

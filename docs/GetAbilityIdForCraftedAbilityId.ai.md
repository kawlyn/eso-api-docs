+++
title = "GetAbilityIdForCraftedAbilityId"
api_version = "101051"
category = "General"
+++

# GetAbilityIdForCraftedAbilityId

Converts a crafted ability ID to the corresponding ability ID used for skill progression and data lookups.

## Signature

```lua
GetAbilityIdForCraftedAbilityId(integer craftedAbilityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability used for progression and data lookups. |

## Example

```lua
local abilityId = GetAbilityIdForCraftedAbilityId(craftedAbilityId)

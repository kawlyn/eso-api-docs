+++
title = "GetCraftedAbilityRepresentativeAbilityId"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityRepresentativeAbilityId

Returns the ID of the representative ability for a given crafted ability ID.

## Signature

```lua
GetCraftedAbilityRepresentativeAbilityId(integer craftedAbilityId, string casterUnitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the representative ability. |

## Example

```lua
local representativeId = GetCraftedAbilityRepresentativeAbilityId(craftedAbilityId)

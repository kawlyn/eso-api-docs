+++
title = "GetAbilityName"
api_version = "101051"
category = "General"
+++

# GetAbilityName

Returns the localized name of an ability given its ID and caster tag.

## Signature

```lua
GetAbilityName(integer abilityId, string casterUnitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityName | string | The localized name of the ability. |

## Example

```lua
local abilityId = 12345
local abilityName = GetAbilityName(abilityId)

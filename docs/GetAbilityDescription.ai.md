+++
title = "GetAbilityDescription"
api_version = "101051"
category = "General"
+++

# GetAbilityDescription

Returns the description text for an ability based on the provided ID and optional rank.

## Signature

```lua
GetAbilityDescription(*integer* _abilityId_, *integer:nilable* _overrideRank_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| overrideRank | integer:nilable | The rank of the ability to use for the description. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text of the ability. |

## Example

```lua
local description = GetAbilityDescription(abilityId)

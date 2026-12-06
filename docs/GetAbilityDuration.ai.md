+++
title = "GetAbilityDuration"
api_version = "101051"
category = "General"
+++

# GetAbilityDuration

Returns the duration of an ability in milliseconds.

## Signature

```lua
GetAbilityDuration(*integer* _abilityId_, *integer:nilable* _overrideRank_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| overrideRank | integer:nilable | The rank of the ability to query. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| durationMs | integer:nilable | The duration of the ability in milliseconds, or nil if unknown. |

## Example

```lua
local durationMS = GetAbilityDuration(12345, 1, "player")

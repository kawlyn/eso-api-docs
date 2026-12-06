+++
title = "GetAbilityCastInfo"
api_version = "101051"
category = "General"
+++

# GetAbilityCastInfo

Retrieves whether an ability is channeled and its duration value.

## Signature

```lua
GetAbilityCastInfo(*integer* _abilityId_, *integer:nilable* _overrideRank_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |
| overrideRank | integer:nilable | The rank of the ability to check, or nil to use the current rank. |
| casterUnitTag | string | The unit tag of the caster to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| channeled | bool:nilable | True if the ability is channeled, nil if unknown. |
| durationValue | integer:nilable | The duration of the ability in milliseconds, or nil if unknown. |

## Example

```lua
local abilityId = 12345
local overrideActiveRank = 1
local overrideCasterUnitTag = "player"
local channeled, durationValue = GetAbilityCastInfo(abilityId, overrideActiveRank, overrideCasterUnitTag)
if channeled then
    print("Ability is channeled for " .. durationValue .. " ms")
end

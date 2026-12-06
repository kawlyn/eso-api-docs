+++
title = "GetAbilityCooldown"
api_version = "101051"
category = "General"
+++

# GetAbilityCooldown

Returns the remaining cooldown time in milliseconds for the specified ability, or nil if the ability is not on cooldown.

## Signature

```lua
GetAbilityCooldown(*integer* _abilityId_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| durationMs | integer:nilable | The remaining cooldown time in milliseconds, or nil if the ability is not on cooldown. |

## Example

```lua
local abilityId = 12345
local casterUnitTag = "player"
local cooldownMS = GetAbilityCooldown(abilityId, casterUnitTag)
if cooldownMS and cooldownMS > 0 then
    print("Ability is on cooldown for " .. cooldownMS .. " ms")
end

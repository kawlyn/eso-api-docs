+++
title = "GetAbilityCraftedAbilityId"
api_version = "101051"
category = "General"
+++

# GetAbilityCraftedAbilityId

Returns the ID of the crafted ability associated with the given ability ID.

## Signature

```lua
GetAbilityCraftedAbilityId(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability, or 0 if none exists. |

## Example

```lua
local craftedAbilityId = GetAbilityCraftedAbilityId(12345)
if craftedAbilityId ~= 0 then
    print("Crafted ability ID: " .. craftedAbilityId)
end

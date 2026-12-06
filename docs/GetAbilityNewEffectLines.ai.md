+++
title = "GetAbilityNewEffectLines"
api_version = "101051"
category = "General"
+++

# GetAbilityNewEffectLines

Retrieves the new effect lines for a specific ability ID.

## Signature

```lua
GetAbilityNewEffectLines(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to retrieve new effect lines for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| newEffect | string | The new effect lines for the specified ability. |

## Example

```lua
local abilityId = 12345
local newEffects = GetAbilityNewEffectLines(abilityId)
d(newEffects)

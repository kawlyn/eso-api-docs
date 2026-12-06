+++
title = "GetAbilityEffectDescription"
api_version = "101051"
category = "General"
+++

# GetAbilityEffectDescription

Returns the description text for a specific ability effect slot.

## Signature

```lua
GetAbilityEffectDescription(*integer* _effectSlotId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| effectSlotId | integer | The slot ID of the ability effect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text of the effect. |

## Example

```lua
local description = GetAbilityEffectDescription(effectSlotId)

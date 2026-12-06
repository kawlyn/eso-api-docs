+++
title = "GetAbilityFxOverrideProgressionId"
api_version = "101051"
category = "General"
+++

# GetAbilityFxOverrideProgressionId

Returns the progression ID associated with a specific ability FX override ID.

## Signature

```lua
GetAbilityFxOverrideProgressionId(*integer* _abilityFxOverrideId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityFxOverrideId | integer | The ID of the ability FX override. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The progression ID for the ability FX override. |

## Example

```lua
local progressionId = GetAbilityFxOverrideProgressionId(12345)

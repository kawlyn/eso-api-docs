+++
title = "GetActiveProgressionSkillAbilityFxOverrideCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetActiveProgressionSkillAbilityFxOverrideCollectibleId

Returns the collectible ID used to override the visual effects of a skill ability progression, or 0 if no override is active.

## Signature

```lua
GetActiveProgressionSkillAbilityFxOverrideCollectibleId(*integer* _progressionId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The progression ID of the skill ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID for the active FX override, or 0 if no override is active. |

## Example

```lua
local progressionId = 12345
local collectibleId = GetActiveProgressionSkillAbilityFxOverrideCollectibleId(progressionId)
if collectibleId ~= 0 then
    -- An FX override collectible is active
end

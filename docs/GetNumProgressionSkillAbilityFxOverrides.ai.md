+++
title = "GetNumProgressionSkillAbilityFxOverrides"
api_version = "101051"
category = "General"
+++

# GetNumProgressionSkillAbilityFxOverrides

Returns the number of ability visual effect overrides for a specific progression ID.

## Signature

```lua
GetNumProgressionSkillAbilityFxOverrides(*integer* _progressionId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The ID of the progression to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAbilityFxOverrides | integer | The number of ability visual effect overrides. |

## Example

```lua
local progressionId = data.skillData.progressionId
local count = GetNumProgressionSkillAbilityFxOverrides(progressionId)
for i = 1, count do
    local collectibleId = GetProgressionSkillAbilityFxOverrideCollectibleIdByIndex(progressionId, i)
    -- Handle collectible
end

+++
title = "GetProgressionSkillAbilityFxOverrideCollectibleIdByIndex"
api_version = "101051"
category = "Collectibles"
+++

# GetProgressionSkillAbilityFxOverrideCollectibleIdByIndex

Retrieves the collectible ID for a specific skill ability FX override style at a given index within a progression.

## Signature

```lua
GetProgressionSkillAbilityFxOverrideCollectibleIdByIndex(*integer* _progressionId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The progression ID. |
| index | luaindex | The index of the FX override. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID. |

## Example

```lua
local progressionId = 12345
local index = 1
local collectibleId = GetProgressionSkillAbilityFxOverrideCollectibleIdByIndex(progressionId, index)

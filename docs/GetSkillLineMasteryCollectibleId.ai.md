+++
title = "GetSkillLineMasteryCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetSkillLineMasteryCollectibleId

Returns the collectible ID associated with the mastery of the specified skill line.

## Signature

```lua
GetSkillLineMasteryCollectibleId(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID for the skill line mastery. |

## Example

```lua
local masteryCollectible = GetSkillLineMasteryCollectibleId(skillLineId)

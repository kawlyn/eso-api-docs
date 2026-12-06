+++
title = "GetChampionSkillJumpPoints"
api_version = "101051"
category = "Group & Instance"
+++

# GetChampionSkillJumpPoints

Returns the jump points for a specific champion skill.

## Signature

```lua
GetChampionSkillJumpPoints(integer championSkillId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| jumpPoint | integer | The jump points for the specified champion skill. |

## Example

```lua
local jumpPoints = {GetChampionSkillJumpPoints(championSkillId)}

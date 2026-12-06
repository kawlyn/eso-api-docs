+++
title = "DoesChampionSkillHaveJumpPoints"
api_version = "101051"
category = "Group & Instance"
+++

# DoesChampionSkillHaveJumpPoints

Checks whether a specific champion skill has jump points.

## Signature

```lua
DoesChampionSkillHaveJumpPoints(championSkillId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasJumpPoints | bool | True if the skill has jump points, false otherwise. |

## Example

```lua
local skillId = 12345
local hasJumpPoints = DoesChampionSkillHaveJumpPoints(skillId)
if hasJumpPoints then
    print("This skill has jump points.")
end

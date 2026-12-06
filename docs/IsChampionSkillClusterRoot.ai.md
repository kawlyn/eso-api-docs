+++
title = "IsChampionSkillClusterRoot"
api_version = "101051"
category = "General"
+++

# IsChampionSkillClusterRoot

Checks if the specified champion skill is a root of a skill cluster.

## Signature

```lua
IsChampionSkillClusterRoot(*integer* _championSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isRoot | bool | True if the skill is a root, false otherwise. |

## Example

```lua
local isRoot = IsChampionSkillClusterRoot(championSkillId)

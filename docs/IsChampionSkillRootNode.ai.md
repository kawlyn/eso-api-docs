+++
title = "IsChampionSkillRootNode"
api_version = "101051"
category = "General"
+++

# IsChampionSkillRootNode

Determines whether a champion skill is a root node.

## Signature

```lua
IsChampionSkillRootNode(*integer* _championSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The unique identifier of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isRoot | bool | True if the skill is a root node, false otherwise. |

## Example

```lua
local isRoot = IsChampionSkillRootNode(championSkillId)

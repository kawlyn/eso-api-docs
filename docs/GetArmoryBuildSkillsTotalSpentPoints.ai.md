+++
title = "GetArmoryBuildSkillsTotalSpentPoints"
api_version = "101051"
category = "General"
+++

# GetArmoryBuildSkillsTotalSpentPoints

Returns the total number of skill points spent for a specific armory build index.

## Signature

```lua
GetArmoryBuildSkillsTotalSpentPoints(*luaindex* _buildIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| spentPoints | integer | The total number of skill points spent for the specified build. |

## Example

```lua
local totalSpent = GetArmoryBuildSkillsTotalSpentPoints(buildIndex)

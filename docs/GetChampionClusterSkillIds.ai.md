+++
title = "GetChampionClusterSkillIds"
api_version = "101051"
category = "General"
+++

# GetChampionClusterSkillIds

Returns a table of skill IDs associated with the specified champion cluster root skill ID.

## Signature

```lua
GetChampionClusterSkillIds(*integer* _rootChampionSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rootChampionSkillId | integer | The ID of the root champion skill for the cluster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillIds | integer | A table containing the IDs of the skills in the champion cluster. |

## Example

```lua
local rootSkillId = 12345
local skillIds = { GetChampionClusterSkillIds(rootSkillId) }
for _, skillId in ipairs(skillIds) do
    print(skillId)
end

+++
title = "GetChampionSkillLinkIds"
api_version = "101051"
category = "General"
+++

# GetChampionSkillLinkIds

Returns the IDs of skills linked to the specified champion skill.

## Signature

```lua
GetChampionSkillLinkIds(championSkillId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| linkedSkillId | integer | The ID of a linked skill. |

## Example

```lua
local skillIds = { GetChampionSkillLinkIds(championSkillId) }
for _, skillId in ipairs(skillIds) do
    -- Process linked skill
end

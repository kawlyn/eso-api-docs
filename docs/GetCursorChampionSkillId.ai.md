+++
title = "GetCursorChampionSkillId"
api_version = "101051"
category = "General"
+++

# GetCursorChampionSkillId

Returns the ID of the champion skill currently held by the cursor.

## Signature

```lua
GetCursorChampionSkillId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer:nilable | The ID of the champion skill currently held by the cursor. |

## Example

```lua
local championSkillId = GetCursorChampionSkillId()
if championSkillId == nil then
    return
end

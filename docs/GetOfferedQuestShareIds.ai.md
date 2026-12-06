+++
title = "GetOfferedQuestShareIds"
api_version = "101051"
category = "General"
+++

# GetOfferedQuestShareIds

Returns a table of quest IDs that are currently being offered for sharing.

## Signature

```lua
GetOfferedQuestShareIds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The ID of a quest offered for sharing. |

## Example

```lua
local questShareIds = { GetOfferedQuestShareIds() }
for i, questId in ipairs(questShareIds) do
    print(questId)
end

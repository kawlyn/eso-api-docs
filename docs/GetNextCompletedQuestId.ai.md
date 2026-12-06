+++
title = "GetNextCompletedQuestId"
api_version = "101051"
category = "General"
+++

# GetNextCompletedQuestId

Returns the next completed quest ID in the player's quest history after the specified quest ID.

## Signature

```lua
GetNextCompletedQuestId(lastQuestId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastQuestId | integer:nilable | The quest ID to search from. If nil, returns the first completed quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextQuestId | integer:nilable | The ID of the next completed quest, or nil if no further quests exist. |

## Example

No examples found in call sites.

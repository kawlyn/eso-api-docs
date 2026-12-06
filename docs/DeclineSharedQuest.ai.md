+++
title = "DeclineSharedQuest"
api_version = "101051"
category = "General"
+++

# DeclineSharedQuest

Declines a quest shared by another player.

## Signature

```lua
DeclineSharedQuest(integer questId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The ID of the quest to decline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function OnDeclineButtonClicked(questId)
    DeclineSharedQuest(questId)
end

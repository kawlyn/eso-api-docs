+++
title = "GetIsTrackedForContentId"
api_version = "101051"
category = "General"
+++

# GetIsTrackedForContentId

Checks whether a specific content item is currently tracked by the player.

## Signature

```lua
GetIsTrackedForContentId([TrackedDataType|#TrackedDataType] trackType, integer contentId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackType | #TrackedDataType | The type of content to check. |
| contentId | integer | The unique ID of the content item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tracked | bool | True if the content is tracked, false otherwise. |

## Example

```lua
if GetIsTrackedForContentId(TRACK_TYPE_QUEST, questId) then
    -- Logic to handle tracked quest
end

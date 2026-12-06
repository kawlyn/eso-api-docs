+++
title = "GetLeaderboardScoreNotificationInfo"
api_version = "101051"
category = "General"
+++

# GetLeaderboardScoreNotificationInfo

Retrieves detailed information about a specific leaderboard score notification identified by its ID.

## Signature

```lua
GetLeaderboardScoreNotificationInfo(*integer* _notificationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| notificationId | integer | The ID of the leaderboard score notification to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| contentType | [LeaderboardScoreNotificationType|#LeaderboardScoreNotificationType] | The type of the leaderboard score notification. |
| contentId | integer | The ID associated with the notification content. |
| contentContextualInfo | integer | Contextual information related to the notification content. |
| score | integer | The score associated with the notification. |
| millisecondsSinceRequest | integer | The time elapsed in milliseconds since the request was made. |
| numMembers | integer | The number of members associated with the notification. |

## Example

```lua
local notificationId = GetNextLeaderboardScoreNotificationId()
while notificationId do
    local contentType, contentId, contentContextualInfo, score, millisecondsSinceRequest, numMembers = GetLeaderboardScoreNotificationInfo(notificationId)
    -- Handle notification data
    notificationId = GetNextLeaderboardScoreNotificationId()
end

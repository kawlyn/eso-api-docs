+++
title = "RemoveLeaderboardScoreNotification"
api_version = "101051"
category = "General"
+++

# RemoveLeaderboardScoreNotification

Removes a specific leaderboard score notification from the interface.

## Signature

```lua
RemoveLeaderboardScoreNotification(*integer* _notificationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| notificationId | integer | The ID of the notification to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RemoveLeaderboardScoreNotification(data.notificationId)

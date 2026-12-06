+++
title = "GetNextLeaderboardScoreNotificationId"
api_version = "101051"
category = "General"
+++

# GetNextLeaderboardScoreNotificationId

Returns the next notification ID in the leaderboard score notification sequence.

## Signature

```lua
GetNextLeaderboardScoreNotificationId(*integer:nilable* _lastId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastId | integer:nilable | The ID of the last notification processed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextId | integer:nilable | The next notification ID in the sequence. |

## Example

```lua
local notificationId = GetNextLeaderboardScoreNotificationId()

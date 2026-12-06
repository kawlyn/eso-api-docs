+++
title = "GetLeaderboardScoreNotificationMemberInfo"
api_version = "101051"
category = "General"
+++

# GetLeaderboardScoreNotificationMemberInfo

Retrieves information about a member in a leaderboard score notification.

## Signature

```lua
GetLeaderboardScoreNotificationMemberInfo(*integer* _notificationId_, *luaindex* _memberIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| notificationId | integer | The ID of the leaderboard score notification. |
| memberIndex | luaindex | The index of the member within the notification. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the member. |
| characterName | string | The character name of the member. |
| isFriend | bool | True if the member is a friend. |
| isGuildMember | bool | True if the member is a guild member. |
| isPlayer | bool | True if the member is the current player. |

## Example

```lua
for memberIndex = 1, numMembers do
    local displayName, characterName, isFriend, isGuildMember, isPlayer = GetLeaderboardScoreNotificationMemberInfo(notificationId, memberIndex)
    if isFriend then
        -- Handle friend logic
    end
end

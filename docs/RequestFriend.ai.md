+++
title = "RequestFriend"
api_version = "101051"
category = "General"
+++

# RequestFriend

Sends a friend request to a specified player with an optional message.

## Signature

```lua
RequestFriend(*string* _charOrDisplayName_, *string* _message_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| charOrDisplayName | string | The character name or display name of the target player. |
| message | string | The message to include with the friend request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local name = "PlayerName"
local message = "Hello"
RequestFriend(name, message)

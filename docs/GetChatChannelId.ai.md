+++
title = "GetChatChannelId"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetChatChannelId

Retrieves the numeric ID for a specified chat channel name.

## Signature

```lua
GetChatChannelId(string name)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the chat channel. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| channelId | ChannelType|#ChannelType | The numeric ID of the channel. |

## Example

```lua
local channelName = "Trade"
local channelId = GetChatChannelId(channelName)

+++
title = "GetDynamicChatChannelName"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetDynamicChatChannelName

Returns the name of a dynamic chat channel based on the provided channel ID.

## Signature

```lua
GetDynamicChatChannelName(*integer* _channelId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| channelId | integer | The ID of the dynamic chat channel. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the dynamic chat channel. |

## Example

```lua
local channelName = GetDynamicChatChannelName(1)

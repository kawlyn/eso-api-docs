+++
title = "GetChannelCategoryFromChannel"
api_version = "101051"
category = "General"
+++

# GetChannelCategoryFromChannel

Returns the category associated with a specific chat channel.

## Signature

```lua
GetChannelCategoryFromChannel(*[ChannelType|#ChannelType]* _channel_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| channel | [ChannelType|#ChannelType] | The specific chat channel to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [ChatChannelCategories|#ChatChannelCategories] | The category associated with the specified channel. |

## Example

```lua
local category = GetChannelCategoryFromChannel(CHAT_CHANNEL_ZONE)

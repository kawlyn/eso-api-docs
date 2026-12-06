+++
title = "IsChannelCategoryCommunicationRestricted"
api_version = "101051"
category = "General"
+++

# IsChannelCategoryCommunicationRestricted

Checks whether a specific chat channel category is restricted from communication.

## Signature

```lua
IsChannelCategoryCommunicationRestricted([ChatChannelCategories|#ChatChannelCategories] channelCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| channelCategory | [ChatChannelCategories|#ChatChannelCategories] | The chat channel category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [RandomRollResult|#RandomRollResult] | The result of the check. |

## Example

```lua
local channelCategory = GetChannelCategoryFromChannel(1)
if not IsChannelCategoryCommunicationRestricted(channelCategory) then
    print("Channel is not restricted")
end

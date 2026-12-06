+++
title = "IsChatBubbleCategoryEnabled"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# IsChatBubbleCategoryEnabled

Checks whether a specific chat channel category is enabled to display chat bubbles.

## Signature

```lua
IsChatBubbleCategoryEnabled([ChatChannelCategories|#ChatChannelCategories] category)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [ChatChannelCategories|#ChatChannelCategories] | The chat channel category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | True if the category is enabled for chat bubbles, false otherwise. |

## Example

```lua
local isEnabled = IsChatBubbleCategoryEnabled(control.data.channelCategories[1])

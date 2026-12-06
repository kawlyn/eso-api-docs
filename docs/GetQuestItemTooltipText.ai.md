+++
title = "GetQuestItemTooltipText"
api_version = "101051"
category = "General"
+++

# GetQuestItemTooltipText

Returns the tooltip text for a quest item based on the provided quest item ID.

## Signature

```lua
GetQuestItemTooltipText(*integer* _questItemId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questItemId | integer | The ID of the quest item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tooltipText | string | The text to display in the tooltip for the quest item. |

## Example

```lua
local questItemId = 12345
local tooltipText = GetQuestItemTooltipText(questItemId)

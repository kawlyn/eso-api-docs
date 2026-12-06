+++
title = "GetQuestItemName"
api_version = "101051"
category = "General"
+++

# GetQuestItemName

Retrieves the localized name of a quest item based on its unique identifier.

## Signature

```lua
GetQuestItemName(*integer* _questItemId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questItemId | integer | The unique identifier of the quest item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemName | string | The localized name of the quest item. |

## Example

```lua
local itemName = GetQuestItemName(questItemId)

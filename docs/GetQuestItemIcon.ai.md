+++
title = "GetQuestItemIcon"
api_version = "101051"
category = "General"
+++

# GetQuestItemIcon

Returns the icon filename for a quest item based on the provided quest item ID.

## Signature

```lua
GetQuestItemIcon(*integer* _questItemId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questItemId | integer | The ID of the quest item to retrieve the icon for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconFilename | textureName | The filename of the icon associated with the quest item. |

## Example

```lua
slotIcon = GetQuestItemIcon(self.pendingSlotData.actionId)

+++
title = "BestowActivityTypeGatingQuest"
api_version = "101051"
category = "General"
+++

# BestowActivityTypeGatingQuest

Grants the quest that gates the specified LFG activity type.

## Signature

```lua
BestowActivityTypeGatingQuest( LFGActivity|number _activity_ )
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| _activity_ | LFGActivity \| number | The activity type to gate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None |  |  |

## Example

```lua
-- Example from ZO_ActivityFinderTemplate_Keyboard:OnAcceptQuestButtonClicked
local filterData = self.filterComboBox:GetSelectedItemData().data
BestowActivityTypeGatingQuest(filterData:GetActivityType())

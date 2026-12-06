+++
title = "CancelRequestJournalQuestConditionAssistance"
api_version = "101051"
category = "General"
+++

# CancelRequestJournalQuestConditionAssistance

Cancels a request for assistance for a specific journal quest condition task.

## Signature

```lua
CancelRequestJournalQuestConditionAssistance(*integer* _taskId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the task to cancel assistance for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CancelRequestJournalQuestConditionAssistance(taskId)

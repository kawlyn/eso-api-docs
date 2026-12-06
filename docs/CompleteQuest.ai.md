+++
title = "CompleteQuest"
api_version = "101051"
category = "General"
+++

# CompleteQuest

Completes the currently active quest.

## Signature

```lua
CompleteQuest()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local function OnCompleteQuest()
    if confirmError then
        ZO_Dialogs_ShowPlatformDialog("CONFIRM_COMPLETE_QUEST_MAX_WARNINGS", { journalQuestIndex = journalQuestIndex, currenciesWithMaxWarning = currenciesWithMaxWarning, amountsAcquiredWithMaxWarning = amountsAcquiredWithMaxWarning })
    else
        CompleteQuest()
    end
end

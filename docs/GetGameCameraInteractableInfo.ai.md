+++
title = "GetGameCameraInteractableInfo"
api_version = "101051"
category = "General"
+++

# GetGameCameraInteractableInfo

Retrieves information about the object currently targeted by the game camera, including interaction availability, quest details, and tool status.

## Signature

```lua
GetGameCameraInteractableInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| interactionExists | bool | Indicates if an interaction exists with the target. |
| interactionAvailableNow | bool | Indicates if the interaction is currently available. |
| questInteraction | bool | Indicates if the target is a quest interaction. |
| questTargetBased | bool | Indicates if the interaction is target-based. |
| questJournalIndex | luaindex | The index of the quest in the journal. |
| questToolIndex | luaindex | The index of the tool required for the interaction. |
| questToolOnCooldown | bool | Indicates if the required tool is on cooldown. |

## Example

```lua
local interactionExists, interactionAvailableNow, questInteraction, questTargetBased, questJournalIndex, questToolIndex, questToolOnCooldown = GetGameCameraInteractableInfo()
if questTargetBased and self:TryHandlingQuestInteraction(questInteraction, questTargetBased, questJournalIndex, questToolIndex, questToolOnCooldown) then
    self.interact:SetHidden(false)
elseif self:TryHandlingInteraction(interactionExists, currentFrameTimeSeconds) then
    self.interact:SetHidden(false)
end
